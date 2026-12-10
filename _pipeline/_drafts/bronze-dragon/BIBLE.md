# Adult Bronze Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 15 |
| Statblocks | MM /monster/8, XMM /monster/8 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1500 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, fly 80 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Reflective bronze scales; wings often tipped with green; a large frill runs down the upper neck. `[bronze-dragon.lore.01]`
- Ribbed, fluted head crest with curving horns, spines on jaw and chin; webbed feet and smooth scales for swimming. `[bronze-dragon.lore.02]`
- Pupils fade with age until the eyes look like glowing green orbs; wyrmlings are yellow tinged green. `[bronze-dragon.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.bronze_dragon.base` | - |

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
| attack_breath_weapons | attack | required | action:Breath Weapons |
| attack_wing_attack | attack | required | legendary:Wing Attack (Costs 2 Actions) |
| attack_rend | attack | required | action:Rend |
| attack_lightning_breath | attack | required | action:Lightning Breath |
| attack_repulsion_breath | attack | required | action:Repulsion Breath |
| attack_thunderclap | attack | required | legendary:Thunderclap |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Breathes a line of lightning or a repulsion cone; can change shape into animals or humanoids. `[bronze-dragon.lore.05]`
- Opposes tyranny and joins armies fighting for a just cause; often helps humans in disguise. `[bronze-dragon.lore.06]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-05
