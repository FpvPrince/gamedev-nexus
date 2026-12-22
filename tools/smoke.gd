extends SceneTree

func _initialize():
    run_checks.call_deferred()

func run_checks():
    var hp := HealthComponent.new()
    var attack := HitboxComponent.new()
    var target := HurtboxComponent.new()
    target.health = hp
    root.add_child(hp)
    root.add_child(attack)
    root.add_child(target)
    attack._on_area_entered(target)
    assert(hp.current_health == 100.0)
    target.team_index = 1
    attack._on_area_entered(target)
    attack._on_area_entered(target)
    assert(hp.current_health == 90.0)
    hp._physics_process(1.0)
    attack._on_area_entered(target)
    assert(hp.current_health == 80.0)
    var inv := InventoryData.new()
    inv.slots.resize(3)
    var herb := InventoryItem.new()
    herb.stackable = true
    herb.max_stack = 3
    herb.weight = 1.0
    assert(inv.add_item(herb, 2) == 0)
    assert(inv.add_item(herb, 3) == 0)
    assert(inv.slots[0].quantity == 3 and inv.slots[1].quantity == 2)
    assert(inv.get_total_weight() == 5.0)
    inv.max_weight = 5.0
    assert(inv.add_item(herb, 1) == 1)
    inv.remove_at(0)
    assert(inv.add_item(InventoryItem.new(), 3) == 1)
    assert(inv.slots[0].quantity == 1 and inv.slots[2].quantity == 1)
    print("NEXUS_OK")
    quit()
