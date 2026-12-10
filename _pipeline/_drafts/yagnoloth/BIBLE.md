# Yagnoloth: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 11 |
| Statblocks | MPMM /monster/249, MTF /monster/134 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 305 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 152.5 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Red-scaled humanoid yugoloth with a small skeletal head, bat-wing ears and one huge knotted left arm. `[yagnoloth.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.yagnoloth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_electrified_touch | attack | required | action:Electrified Touch |
| attack_massive_arm | attack | required | action:Massive Arm |
| attack_battlefield_cunning | attack | required | action:Battlefield Cunning |
| attack_life_leech | attack | required | action:Life Leech |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Negotiator and battlefield commander for yugoloth armies. `[yagnoloth.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
