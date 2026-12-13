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
    return [list $loc $row $orient $step]
}
proc sinks {} {
    set targets {}
    set endpoints {}
    set blocked {}
    set tight {}
    foreach scene [::design::scenes] {
        foreach p [::design::timing_paths $scene setup -slack_max 45 -group_path_count 1000000 -endpoint_path_count 1] {
            dict set tight [get_full_name [get_property $p endpoint]] 1
        }
    }
    foreach scene [::design::scenes] {
        set branches {}
        dict for {name pair} [::design::violating_paths $scene hold] {
            lassign $pair s path
            if {![regexp {/(D|SI)$} $name]} continue
            dict set endpoints $name 1
            if {![dict exists $tight $name]} {
                set pin [sta::sta_to_db_pin [get_property $path endpoint]]
                if {$pin eq "NULL" || [[$pin getMTerm] getIoType] ne "INPUT"} continue
                set inst [$pin getInst]
                set net [$pin getNet]
                if {[$inst isDoNotTouch] || [$inst getPlacementStatus] ne "PLACED" ||
                    ![regexp {^(DFF|SDF)} [::design::master_name $inst]] ||
                    $net eq "NULL" || [$net isDoNotTouch] || [$net getSigType] ne "SIGNAL" ||
                    [$net isSpecial]} continue
                if {![dict exists $targets $pin] || $s<[lindex [dict get $targets $pin] 0]} {
                    dict set targets $pin [list $s $pin]
                }
                continue
            }
            dict set blocked $name 1
            # Walk backwards to the latest noncritical data input before a merge.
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
                if {$margin<45 || $margin>1e8} continue
                if {![dict exists $targets $pin] || $s<[lindex [dict get $targets $pin] 0]} {
                    dict set targets $pin [list $s $pin]
                }
                break
            }
        }
    }
    puts "split endpoints=[dict size $endpoints] tight=[dict size $blocked] pins=[dict size $targets]"
    return [lsort -real -index 0 [dict values $targets]]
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
proc accept {initial before after} {
    set improved 0
    dict for {key pair} $before {
        lassign $pair w t
        lassign [dict get $after $key] nw nt
        if {[string match *,setup $key]} {
            lassign [dict get $initial $key] w0 t0
            if {$nw<1.01*$w0 || $nt<1.01*$t0} {return 0}
        } else {
            if {$nw<min(-10,$w) || $nt<min(-1000,$t)} {return 0}
            if {$nt<$t+0.01} continue
            set improved 1
        }
    }
    return [expr {$improved && [penalty $after]<[penalty $before]}]
}
proc run {} {
    set block [ord::get_db_block]
    set master [[ord::get_db] findMaster INVx1_ASAP7_75t_R]
    if {$master eq "NULL"} return
    set initial [measure]
    puts "split input $initial"
    set before $initial
    variable gaps
    set id 0
    for {set pass 0} {$pass<4} {incr pass} {
        if {[penalty $before]==0} break
        set candidates [sinks]
        if {![llength $candidates]} break
        if {!$pass} {whitespace $block $master}
        set edits {}
        set far 0
        foreach candidate $candidates {
            lassign $candidate slack pin
            # Reserve both footprints before disconnecting anything. Restore
            # the first interval if no second slot exists in the neighborhood.
            set pair {}
            set remote 0
            foreach leg {first second} {
                set site [reserve [$pin getInst] [$master getWidth] 8 12]
                if {$site eq {}} {
                    set site [reserve [$pin getInst] [$master getWidth] 48 64]
                    set remote 1
                }
                if {$site eq {}} break
                lappend pair $site
            }
            if {[llength $pair]!=2} {
                if {[llength $pair]} {
                    lassign [lindex $pair 0] x y orient step
                    lappend gaps($y) [list $x [expr {$x+[$master getWidth]}] $step $orient]
                }
                continue
            }
            incr far $remote
            foreach site $pair {
                lassign $site x y orient
                while {1} {
                    set name delay_pair_[incr id]
                    if {[$block findInst $name] eq "NULL" && [$block findNet ${name}_out] eq "NULL"} break
                }
                set old [$pin getNet]
                set inv [odb::dbInst_create $block $master $name]
                $inv setOrient $orient
                $inv setLocation $x $y
                $inv setPlacementStatus PLACED
                set new [odb::dbNet_create $block ${name}_out]
                $pin disconnect
                [$inv findITerm A] connect $old
                [$inv findITerm Y] connect $new
                $pin connect $new
                lappend edits [list $pin $old $inv $new]
            }
        }
        puts "split pairs=[expr {[llength $edits]/2}] far=$far no_site=[expr {[llength $candidates]-[llength $edits]/2}]"
        if {![llength $edits]} break
        ::design::timing_changed
        set after [measure]
        set keep [accept $initial $before $after]
        puts "split trial [llength $edits] far=$far keep=$keep penalty=[penalty $after] $after"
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
    array unset gaps
}
run
