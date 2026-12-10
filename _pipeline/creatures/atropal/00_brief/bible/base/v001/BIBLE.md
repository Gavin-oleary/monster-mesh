# Atropal: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | undead / H / 13 |
| Statblocks | ToA /monster/9 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 366 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 0 ft, fly 50 ft, hover 50 ft |

## Appearance

Canon: 5e/5.5e.

- Bloated, grotesque, unfinished undead godling with wet, wrinkled dead skin and an enlarged hairless head. `[atropal.lore.01]`
- Skinny arms with tiny clawed hands and useless atrophied legs; it always flies, often trailing an umbilical cord. `[atropal.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.atropal.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_touch | attack | required | action:Touch |
| attack_ray_of_cold | attack | required | action:Ray of Cold |
| attack_life_drain | attack | required | action:Life Drain |
| attack_summon_wraith | attack | required | action:Summon Wraith |
| attack_wail | attack | required | legendary:Wail (Costs 3 Actions) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Spiteful stillborn godling of death, filled with hatred for the living. `[atropal.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
