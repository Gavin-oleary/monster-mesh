# Adult Brass Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 13 |
| Statblocks | MM /monster/7, XMM /monster/7 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1200 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, burrow 40 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Wings joined to the body all the way to the tail tip, so they look triangular from below; widest at the shoulder. `[brass-dragon.lore.01]`
- Brass-coloured scales that grow glossier with age; a large curved head plate sweeps up from the eyes and cheeks into two points; two chin horns. `[brass-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.brass_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_tail | attack | required | action:Tail |
| attack_frightful_presence | attack | required | action:Frightful Presence |
| attack_breath_weapons | attack | required | action:Breath Weapons |
| attack_wing_attack | attack | required | legendary:Wing Attack (Costs 2 Actions) |
| attack_rend | attack | required | action:Rend |
| attack_fire_breath | attack | required | action:Fire Breath |
| attack_sleep_breath | attack | required | action:Sleep Breath |
| attack_scorching_sands | attack | required | legendary:Scorching Sands |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- The most talkative of true dragons; breathes a line of fire or sleep gas and attacks with bite, claws and tail. `[brass-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
