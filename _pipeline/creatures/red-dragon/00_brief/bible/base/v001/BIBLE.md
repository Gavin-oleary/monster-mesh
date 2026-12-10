# Adult Red Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 17 |
| Statblocks | MM /monster/12, XMM /monster/12 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1500 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, climb 40 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Scarlet-scaled chromatic dragon with the widest wingspan of all dragons; scales thicken and darken with age. `[red-dragon.lore.01]`
- Swept-back horns and a frilled head; wing trailing edge joins the body behind the hind legs. `[red-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.red_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_tail | attack | required | action:Tail |
| attack_frightful_presence | attack | required | action:Frightful Presence |
| attack_fire_breath | attack | required | action:Fire Breath |
| attack_wing_attack | attack | required | legendary:Wing Attack (Costs 2 Actions) |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Arrogant and greedy; breathes fire, attacks with bite, claws and tail. `[red-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
