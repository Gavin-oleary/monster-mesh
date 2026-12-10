# Salamander: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | elemental / L / 5 |
| Statblocks | MM /monster/346, XMM /monster/382 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 400 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Serpentine fire creature with a humanoid torso, head and arms, and spines on head, arms and back. `[salamander.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.salamander.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_spear | attack | required | action:Spear |
| attack_tail | attack | required | action:Tail |
| attack_flame_spear | attack | required | action:Flame Spear |
| attack_constrict | attack | required | action:Constrict |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Greedy and cruel; skilled metalsmiths living in feudal societies. `[salamander.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
