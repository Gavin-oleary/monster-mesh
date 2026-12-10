# Bulette: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 5 |
| Statblocks | MM /monster/70, XMM /monster/81 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 366 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, burrow 40 ft |

## Appearance

Canon: 5e/5.5e.

- Body covered in thick layered plates; bullet- or shark-shaped head with a huge mouth; stumpy powerful legs. `[bulette.lore.01]`
- Blue-brown armour at head and rear, grey-blue to blue-green between; yellow eyes with blue-green pupils. `[bulette.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.bulette.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_bite | attack | required | action:Bite |
| attack_deadly_leap | attack | required | action:Deadly Leap |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Tunnels through earth with its claws, senses vibrations and erupts jaws-first under prey. `[bulette.lore.04]`
- Fears nothing and attacks regardless of numbers; treats anything that moves as food. `[bulette.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
