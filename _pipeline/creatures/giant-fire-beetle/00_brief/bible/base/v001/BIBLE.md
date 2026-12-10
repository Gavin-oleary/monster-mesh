# Giant Fire Beetle: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / S / 0 |
| Statblocks | MM /monster/167, XMM /monster/181 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 60 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 60.0 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Smallest of the giant beetles, with glowing glands that shed light. `[giant-fire-beetle.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.giant_fire_beetle.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Its glowing glands keep shining for days after it dies and are used as light sources. `[giant-fire-beetle.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
