# Guard Drake: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / M / 2 |
| Statblocks | HotDQ /monster/10, MPMM /monster/124 |
| Body plan family | quadruped |
| Route | G_gapfill |
| Render path | nanite_skinned |
| Primary measure | length = 180 cm (provisional_default) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e (MPMM).

- Looks like the chromatic dragon whose scales made it, but wingless, stunted, squat and muscular. `[guard-drake.lore.01]`
- Skin and scale colour as the contributing dragon (black, blue, green, red, white). `[guard-drake.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.guard_drake.base` | - |
| red | material |  | `creature.guard_drake.red` | material instance only |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_tail | attack | required | action:Tail |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Obedient and territorial watch beast; trained to guard-dog level of simple commands. Imprints on whoever feeds it first, with an aggressive but trusting bond. `[guard-drake.lore.04]`
- Fights mainly with bite and a strong tail. `[guard-drake.lore.05]`

## Open conflicts

- size wording
- growth time
- HotDQ edition

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-05, PD-07
