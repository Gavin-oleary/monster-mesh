# Peryton: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 2 |
| Statblocks | MM /monster/307, XMM /monster/339 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 200 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 20 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Giant-eagle body with dark green feathers and a deer-shaped head bearing steel-hard black antlers. `[peryton.lore.01]`
- Jagged fangs, razor talons and glowing orange-red eyes. `[peryton.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.peryton.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_gore | attack | required | action:Gore |
| attack_talons | attack | required | action:Talons |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Hunts humanoids, diving from above with antlers and talons. `[peryton.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
