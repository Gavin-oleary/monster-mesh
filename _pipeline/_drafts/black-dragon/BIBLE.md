# Adult Black Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 14 |
| Statblocks | MM /monster/4, XMM /monster/5 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1200 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, fly 80 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Slender, wiry chromatic dragon; horns grow from the sides of the head, curl round and point forward. `[black-dragon.lore.01]`
- A large frill on the upper neck; skull-like face as the scales around the horns thin with age. `[black-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.black_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_tail | attack | required | action:Tail |
| attack_frightful_presence | attack | required | action:Frightful Presence |
| attack_acid_breath | attack | required | action:Acid Breath |
| attack_wing_attack | attack | required | legendary:Wing Attack (Costs 2 Actions) |
| attack_rend | attack | required | action:Rend |
| attack_cloud_of_insects | attack | required | legendary:Cloud of Insects |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Cruel ambush hunter; breathes a line of acid, swims well and attacks with bite, claws and tail. `[black-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
