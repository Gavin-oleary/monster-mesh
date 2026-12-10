# Adult Deep Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 11 |
| Statblocks | FRAiF /monster/0, FTD /monster/2 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 900 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, burrow 30 ft, fly 80 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Slender, agile dragon with a snakelike body, narrow wings and thin limbs for crawling through Underdark tunnels. `[deep-dragon.lore.01]`
- Smooth scales, amethyst in light and nearly black in the dark; older dragons grow fungus around head and neck. `[deep-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.deep_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| move_fly | move | required | fly |
| move_swim | move | required | swim |
| attack_rend | attack | required | action:Rend |
| attack_nightmare_breath | attack | required | action:Nightmare Breath |
| attack_spore_salvo | attack | required | legendary:Spore Salvo |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_tail | attack | required | action:Tail |
| attack_commanding_spores | attack | required | legendary:Commanding Spores |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Patient, cunning and selfish; prefers to manipulate and bargain rather than risk a fight. `[deep-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
