# Wolf: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / M / 1/4 |
| Statblocks | MM /monster/425, XMM /monster/479 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 152 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Lean canine predator with a thick grey coat, long muzzle, upright ears and bushy tail. `[wolf.lore.01]`
- Coat colour varies from grey to brown and white; the chosen art shows a pale grey wolf. `[wolf.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.wolf.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Hunts in packs, using keen hearing and smell; knocks prey prone with its bite. `[wolf.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
