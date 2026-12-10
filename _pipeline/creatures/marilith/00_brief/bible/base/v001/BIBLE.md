# Marilith: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 16 |
| Statblocks | MM /monster/266, XMM /monster/292 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 500 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft |

## Appearance

Canon: 5e/5.5e.

- Upper body of a six-armed humanoid woman, lower body a giant green snake; a decorated weapon in each hand, bangles and jewellery. `[marilith.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.marilith.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_longsword | attack | required | action:Longsword |
| attack_tail | attack | required | action:Tail |
| attack_pact_blade | attack | required | action:Pact Blade |
| attack_constrict | attack | required | action:Constrict |
| attack_teleport | attack | required | bonus:Teleport |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Domineering, cunning demon general who can coordinate other demons. `[marilith.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
