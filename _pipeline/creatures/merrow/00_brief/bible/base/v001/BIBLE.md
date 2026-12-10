# Merrow: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 2 |
| Statblocks | MM /monster/270, XMM /monster/297 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 10 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- A monstrous, merfolk-like creature from the Abyss: humanoid upper body with claws and a fanged maw over a long fish tail. `[merrow.lore.01]`
- Usually carries a barbed harpoon on a line. `[merrow.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.merrow.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_harpoon | attack | required | action:Harpoon |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Fights with harpoon, claws and bite; sent by Demogorgon to terrorise coastal waters. `[merrow.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
