# Boar: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / M / 1/4 |
| Statblocks | MM /monster/61, XMM /monster/72 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 150 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Thick brown or grey fur with sharp tusks jutting from beneath the snout. `[boar.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.boar.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_tusk | attack | required | action:Tusk |
| attack_gore | attack | required | action:Gore |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Not predatory, but ill-tempered and territorial. `[boar.lore.02]`
- Has a highly developed sense of smell. `[boar.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
