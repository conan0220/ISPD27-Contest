# Per-scene negative slack, in Liberty time units (ps).
proc measure {} {
    set metrics {}
    foreach scene [::design::scenes] {
        foreach kind {setup hold} {
            set worst 0.0
            set total 0.0
            dict for {name pair} [::design::violating_paths $scene $kind] {
                set s [lindex $pair 0]
                set worst [expr {min($worst,$s)}]
                set total [expr {$total+$s}]
            }
            dict set metrics $scene,$kind [list $worst $total]
        }
    }
    return $metrics
}

# Build disjoint free intervals on the actual site grid. Never move existing cells.
proc occupy {box} {
    variable occupied
    variable pitch
    variable base
    set lo [$box xMin]
    set hi [$box xMax]
    set y [expr {$base+( [$box yMin]-$base )/$pitch*$pitch}]
    for {} {$y < [$box yMax]} {incr y $pitch} {
        lappend occupied($y) [list $lo $hi]
    }
}
proc whitespace {block master} {
    variable occupied
    variable pitch
    variable base
    variable gaps
    set pitch [$master getHeight]
    set rows [$block getRows]
    if {![llength $rows]} {return}
    set base [lindex [[lindex $rows 0] getOrigin] 1]
    foreach inst [$block getInsts] {occupy [$inst getBBox]}
    foreach obs [$block getBlockages] {occupy [$obs getBBox]}
    foreach row $rows {
        lassign [$row getOrigin] x y
        set step [$row getSpacing]
        if {[$row getOrient] ni {R0 MX} || $step <= 0 ||
            [[$row getSite] getHeight] != $pitch || ($y-$base)%$pitch} {continue}
        set end [expr {$x+[$row getSiteCount]*$step}]
        set pos $x
        if {![info exists occupied($y)]} {set occupied($y) {}}
        foreach interval [lsort -integer -index 0 [linsert $occupied($y) end [list $end $end]]] {
            lassign $interval left right
            if {$pos+[$master getWidth] <= $left} {
                lappend gaps($y) [list $pos $left $step [$row getOrient]]
            }
            set pos [expr {max($pos,$x+($right-$x+$step-1)/$step*$step)}]
            if {$pos >= $end} break
        }
    }
    array unset occupied
}
proc reserve {inst width rows radius} {
    variable gaps
    variable pitch
    lassign [$inst getLocation] x y
    set best {}
    set cost [expr {$radius*$pitch}]
    for {set dy [expr {-$rows}]} {$dy<=$rows} {incr dy} {
        set row [expr {$y+$dy*$pitch}]
        if {![info exists gaps($row)] || abs($row-$y)>=$cost} continue
        set i -1
        foreach gap $gaps($row) {
            incr i
            lassign $gap a b step orient
            if {$width%$step || $b-$a<$width} continue
            set offset [expr {max(0,min(($b-$a-$width)/$step,($x-$a+$step/2)/$step))}]
            set loc [expr {$a+$offset*$step}]
            set d [expr {abs($loc-$x)+abs($row-$y)}]
            if {$d<$cost} {
                set cost $d
                set best [list $loc $row $orient $i $gap]
            }
        }
    }
    if {$best eq {}} {return {}}
    lassign $best loc row orient i gap
    lassign $gap a b step
    set gaps($row) [lreplace $gaps($row) $i $i [list $a $loc $step $orient] \
        [list [expr {$loc+$width}] $b $step $orient]]
    return [list $loc $row $orient]
}
# A latch's clock and D connections stay intact. Delay only a generic
# combinational input on the violating path, after collecting all paths.
proc latch_paths {} {
    set targets {}
    set cost 0.0
    set checks {}
    foreach scene [::design::scenes] {
        set worst 0.0
        set count 0
        set branches {}
        dict for {name pair} [::design::violating_paths $scene hold] {
            lassign $pair s path
            if {![string match */D $name]} continue
            set end [sta::sta_to_db_pin [get_property $path endpoint]]
            if {$end eq "NULL" || ![regexp {^DL} [::design::master_name [$end getInst]]]} continue
            set worst [expr {min($worst,$s)}]
            incr count
            set cost [expr {$cost-$s}]
            set branch {}
            foreach pt [lreverse [lrange [get_property $path points] 1 end-1]] {
                set staPin [get_property $pt pin]
                set pin [sta::sta_to_db_pin $staPin]
                if {$pin eq "NULL" || [[$pin getMTerm] getIoType] ne "INPUT"} continue
                set inst [$pin getInst]
                set net [$pin getNet]
                if {$net eq "NULL" || [$net isDoNotTouch] || [$net getSigType] ne "SIGNAL" ||
                    [$net isSpecial] || [::design::protected $inst] ||
                    ![regexp {^(A|O|N|X|M|HA|FA|INV|BUF)} [::design::master_name $inst]]} continue
                lappend branch [list $pin $staPin]
            }
            if {[llength $branch]} {lappend branches [list $s $branch]}
        }
        # Slack queries may invalidate OpenSTA PathEnd objects. All paths in
        # this scene have already been converted to stable pin handles.
        foreach candidate $branches {
            lassign $candidate s branch
            foreach item $branch {
                lassign $item pin staPin
                set margin [get_property $staPin slack_max]
                if {$margin<60 || $margin>1e8} continue
                if {![dict exists $targets $pin] || $s<[lindex [dict get $targets $pin] 0]} {
                    dict set targets $pin [list $s $pin]
                }
                break
            }
        }
        dict set checks $scene [list $worst $count]
    }
    puts "latch checks=$checks deficit=$cost eligible=[dict size $targets]"
    return [list $cost [lsort -real -index 0 [dict values $targets]]]
}
# Unweighted sum suffices when every scene is non-worsening.
proc penalty {metrics} {
    set p 0.0
    dict for {key pair} $metrics {
        if {[string match *,hold $key]} {
            lassign $pair w t
            set p [expr {$p+max(0,-$w-10)/10.001+max(0,-$t-1000)/1000.001}]
        }
    }
    return $p
}
proc accept {initial before after cost next} {
    if {$next >= $cost || [penalty $after]>[penalty $before]} {return 0}
    dict for {key pair} $before {
        lassign [dict get $after $key] nw nt
        if {[string match *,setup $key]} {
            lassign [dict get $initial $key] w0 t0
            if {$nw<1.01*$w0 || $nt<1.01*$t0} {return 0}
        } else {
            lassign $pair w t
            if {$nw<$w || $nt<$t} {return 0}
        }
    }
    return 1
}
proc run {} {
    set block [ord::get_db_block]
    set master [[ord::get_db] findMaster BUFx2_ASAP7_75t_R]
    if {$master eq "NULL"} return
    lassign [latch_paths] cost candidates
    if {![llength $candidates]} return
    set initial [measure]
    puts "latch input $initial"
    set before $initial
    set id 0
    for {set pass 0} {$pass<4} {incr pass} {
        if {![llength $candidates]} break
        if {!$pass} {whitespace $block $master}
        set edits {}
        set far 0
        foreach candidate $candidates {
            lassign $candidate slack pin
            set site [reserve [$pin getInst] [$master getWidth] 8 12]
            if {$site eq {}} {
                set site [reserve [$pin getInst] [$master getWidth] 48 64]
                if {$site ne {}} {incr far}
            }
            if {$site eq {}} {set site [reserve [$pin getInst] [$master getWidth] 192 256]}
            if {$site eq {}} continue
            lassign $site x y orient
            while {1} {
                set name delay_latch_[incr id]
                if {[$block findInst $name] eq "NULL" && [$block findNet ${name}_out] eq "NULL"} break
            }
            set old [$pin getNet]
            set buf [odb::dbInst_create $block $master $name]
            $buf setOrient $orient
            $buf setLocation $x $y
            $buf setPlacementStatus PLACED
            set new [odb::dbNet_create $block ${name}_out]
            $pin disconnect
            [$buf findITerm A] connect $old
            [$buf findITerm Y] connect $new
            $pin connect $new
            lappend edits [list $pin $old $buf $new]
        }
        if {![llength $edits]} break
        ::design::timing_changed
        set after [measure]
        lassign [latch_paths] next candidates
        set keep [accept $initial $before $after $cost $next]
        set cost $next
        puts "latch trial [llength $edits] far=$far keep=$keep penalty=[penalty $after] $after"
        if {!$keep} {
            foreach edit [lreverse $edits] {
                lassign $edit pin old buf new
                $pin disconnect
                $pin connect $old
                odb::dbInst_destroy $buf
                odb::dbNet_destroy $new
            }
            ::design::timing_changed
            break
        }
        set before $after
    }
    variable gaps
    array unset gaps
}
run
