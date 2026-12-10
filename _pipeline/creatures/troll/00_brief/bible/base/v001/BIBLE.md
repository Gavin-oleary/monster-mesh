# Troll: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / L / 5 |
| Statblocks | MM /monster/395, XMM /monster/443 |
| Body plan family | biped_monster |
| Route | K |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Gangly giant with long ungainly legs, a deceptively thin body and long arms ending in large claws; walks with a severe hunch so the backs of the hands drag on the ground, and the arms hang still when it runs. `[troll.lore.01]`
- Thick rubbery hide in mossy green, putrid grey, or mottled grey-green; messy hair-like growth on the skull, black or iron/steel grey. `[troll.lore.02]`
- Misshapen brute; 5.5e framing is a 'loathsome, regenerating lurker'. `[troll.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.troll.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Regenerates from wounds and regrows severed limbs, even the head; severed limbs keep moving and attacking. Only fire or acid stops the regeneration. `[troll.lore.05]`
- Can reattach severed parts; enraged trolls single out whoever is using fire or acid on them. `[troll.lore.06]`
- Fights by flailing wildly with clawed hands plus a fierce bite, seldom uses weapons, sometimes throws large stones before closing in; no fear of death. `[troll.lore.07]`
- Surprisingly agile and a skilled climber despite the awkward build. `[troll.lore.08]`
- Creeps out to prey on smaller creatures and drags captives back to its lair; seeks revenge on those who felled it if it recovers. `[troll.lore.09]`

## Open conflicts

- solitary vs clan
- habitat emphasis
- creature type across editions

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
