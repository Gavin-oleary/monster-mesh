# Animated Stove: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / L / 3 |
| Statblocks | WDMM /monster/5 |
| Body plan family | rigid_object |
| Route | B |
| Render path | nanite_skinned |
| Primary measure | height = 200 cm (provisional_default) |
| Collision capsule | r 68.0 cm, half-height 100.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: WDMM (unique encounter).

- An iron stove standing against the wall of a storeroom; when it wakes it tears free of its stovepipe and charges on clawed feet. `[animated-stove.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.animated_stove.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| attack_belch_fire_4 | attack | required | action:Belch Fire 4 |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Animated by an animate objects spell made permanent by wish; attacks intruders. `[animated-stove.lore.03]`
- Belches a 15 ft cone of fire (recharge); blindsight 30 ft, blind beyond. Walking speed 30 ft. `[animated-stove.lore.04]`
- Animated objects with legs walk or run, four or more legs move faster than humanoids; big ones trample or crush with their bulk. `[animated-stove.lore.07]`

## Open conflicts

- no species page

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-05, PD-07, PD-08
