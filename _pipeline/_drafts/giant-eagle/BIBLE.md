# Giant Eagle: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / L / 1 |
| Statblocks | MM /monster/165, XMM /monster/179 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 10 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Huge, keen-eyed bird of prey. `[giant-eagle.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.giant_eagle.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_beak | attack | required | action:Beak |
| attack_talons | attack | required | action:Talons |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Intelligent and proud; speaks Auran, understands Common and expects respect. `[giant-eagle.lore.02]`
- Sometimes allies with good creatures and serves as a mount. `[giant-eagle.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
