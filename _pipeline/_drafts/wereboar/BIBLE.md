# Wereboar: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | humanoid / M / 4 |
| Statblocks | MM /monster/416, XMM /monster/470 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 213 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 106.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Hulking boar-headed humanoid in hybrid form, with tusks, coarse dark hide and a heavy maul. `[wereboar.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.wereboar.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_maul | attack | required | action:Maul (Humanoid or Hybrid Form Only) |
| attack_tusks | attack | required | action:Tusks (Boar or Hybrid Form Only) |
| attack_gore | attack | required | action:Gore (Boar or Hybrid Form Only) |
| attack_javelin | attack | required | action:Javelin (Humanoid or Hybrid Form Only) |
| attack_tusk | attack | required | action:Tusk (Boar or Hybrid Form Only) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Ill-tempered lycanthrope that charges into battle. `[wereboar.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
