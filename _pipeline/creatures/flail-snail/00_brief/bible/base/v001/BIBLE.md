# Flail Snail: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | elemental / L / 3 |
| Statblocks | MPMM /monster/98, VGM /monster/51 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 10 ft |

## Appearance

Canon: 5e/5.5e.

- Giant snail with four to six (usually five) tentacles that sway constantly, faster when it is agitated. `[flail-snail.lore.01]`
- Shell shimmers with a magical, multicoloured sheen. `[flail-snail.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.flail_snail.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_flail_tentacle | attack | required | action:Flail Tentacle |
| attack_scintillating_shell | attack | required | action:Scintillating Shell (Recharges after a Short or Long Rest) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Slow and docile unless threatened. `[flail-snail.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
