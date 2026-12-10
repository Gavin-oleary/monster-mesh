# Elephant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / H / 4 |
| Statblocks | MM /monster/126, XMM /monster/142 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 550 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Large grey-brown beast with ivory tusks and a trunk. `[elephant.lore.01]`
- Varieties range from larger wild elephants to smaller trainable ones; mammoths are cousins. `[elephant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.elephant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_gore | attack | required | action:Gore |
| attack_stomp | attack | required | action:Stomp |
| attack_trample | attack | required | bonus:Trample |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Charges and tramples when it attacks; lives alone or in herds of six to thirty. `[elephant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
