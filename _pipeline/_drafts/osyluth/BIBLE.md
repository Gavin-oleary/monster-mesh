# Bone Devil: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 9 |
| Statblocks | MM /monster/62, XMM /monster/73 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 40 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- Gaunt, skeletal devil with dry taut skin, a skull-like head and a giant scorpion tail. `[osyluth.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.osyluth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_claw | attack | required | action:Claw |
| attack_sting | attack | required | action:Sting |
| attack_infernal_sting | attack | required | action:Infernal Sting |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Cruel overseer that polices lesser devils. `[osyluth.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
