# Awakened Tree: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | plant / H / 2 |
| Statblocks | MM /monster/36, XMM /monster/42 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 600 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 300.0 cm (space 15 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- An ordinary tree of its kind given intelligence, usually by the awaken spell; motionless it looks like any tree. `[awakened-tree.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.awakened_tree.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Speaks the language of its creator. `[awakened-tree.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
