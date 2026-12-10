# Lemure: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 0 |
| Statblocks | MM /monster/251, XMM /monster/277 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 152 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 76.0 cm (space 5 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- A blob of molten, stinking flesh that oozes along the ground; formless below the waist. `[lemure.lore.01]`
- Vaguely humanoid head and torso with melting features fixed in a look of horror. `[lemure.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.lemure.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_fist | attack | required | action:Fist |
| attack_vile_slime | attack | required | action:Vile Slime |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Almost mindless; gibbers constantly and fights in hordes with its fists. `[lemure.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
