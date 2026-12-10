# Purple Worm: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / G / 15 |
| Statblocks | MM /monster/321, XMM /monster/360 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 136.0 cm, half-height 600.0 cm (space 20 ft) |
| Movement | walk 50 ft, burrow 50 ft |

## Appearance

Canon: 5e/5.5e.

- Enormous worm armoured in dark purple chitin plates; a toothed maw at one end and a venomous stinger at the other. `[purple-worm.lore.01]`
- Moves by compressing and stretching its segmented body; bursts out of the ground to attack. `[purple-worm.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.purple_worm.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_bite | attack | required | action:Bite |
| attack_tail_stinger | attack | required | action:Tail Stinger |
| attack_swallow | attack | required | bonus:Swallow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Animal intelligence; homes in on loud noise underground; swallows prey whole and stings with its tail. `[purple-worm.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
