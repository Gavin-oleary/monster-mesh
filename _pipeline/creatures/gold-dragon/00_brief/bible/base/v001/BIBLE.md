# Adult Gold Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 17 |
| Statblocks | MM /monster/10, XMM /monster/10 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1500 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, fly 80 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Short face with long smooth horns sweeping back from nose and brow, neck frills, and four pairs of whisker-like barbels hanging from mouth and nostrils. `[gold-dragon.lore.01]`
- Broad sail-like wings run from the shoulders to the end of a very long tail; flight is a rippling, swimming motion. `[gold-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gold_dragon.base` | - |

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
| attack_fire_breath | attack | required | action:Fire Breath |
| attack_weakening_breath | attack | required | action:Weakening Breath |
| attack_banish | attack | required | legendary:Banish |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Wise and just; breathes a cone of fire or weakening gas and attacks with bite, claws and tail. `[gold-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
