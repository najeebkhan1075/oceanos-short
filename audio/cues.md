# Sultana Steamboat - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 2,986,050 samples = 62.209 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 3.7 LU, max momentary -8.7 LUFS, max short-term -11.5 LUFS
- Stems: voice -13.6 LUFS, music -22.7 LUFS, sfx -30.2 LUFS (voice gain +6.20 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 5.93 dB, active (>0.1 dB) on 23.21 % of samples, >0.5 dB on 12.03 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         3.8 LU
    Threshold: -34.2 LUFS
    LRA low:   -16.0 LUFS
    LRA high:  -12.2 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-6.55 | -12.0 | -21.5 | -43.1 | -21.4 | 9.5 | 12.2 | 4.4 |
| setting | 6.55-14.61 | -12.1 | -22.6 | -30.7 | -22.0 | 9.9 | 7.9 | 3.2 |
| action | 14.61-14.61 | - | - | - | - | 0.0 | nan | nan |
| burst (dropout) | 14.61-24.60 | -13.2 | -17.2 | -30.2 | -17.6 | 4.5 | 6.6 | 0.2 |
| return | 24.60-38.10 | -14.0 | -26.0 | -33.5 | -25.2 | 11.1 | 12.8 | 5.0 |
| bowl | 38.10-49.63 | -14.2 | -25.7 | -29.0 | -24.9 | 10.7 | 10.5 | 5.5 |
| consequence | 49.63-55.45 | -15.0 | -25.5 | -42.3 | -25.4 | 10.4 | 9.1 | 5.4 |
| callback | 55.45-62.21 | -15.9 | -26.9 | -38.9 | -27.1 | 11.2 | 13.4 | 7.5 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.4, setting -7.3, action +0.0, return -9.0, bowl -9.4, consequence -9.9, callback -11.0, dropout +0.0.

Rides (music only, dB): 5.90-6.50 s -3.0, 23.70-24.30 s -4.0, 58.20-59.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.6 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | forest town air: breeze, river, distant birds (hook-setting) | -29 | -29.0 | -42.6 | +0.00 |
| 2 | 6.553 | 196.6 | family_murmur | dock crowd murmur | -10 | -16.0 | -29.8 | +0.00 |
| 3 | 14.607 | 438.2 | amb_blast (bed, integrated) | typhoon wind and sea rumble bed | -18 | -18.0 | -31.6 | +0.00 |
| 4 | 14.607 | 438.2 | fall_whistle | great wave whoosh | -6 | -12.0 | -25.6 | +0.00 |
| 5 | 14.607 | 438.2 | impact_boom | capsize wave, then quiet | -12 | -18.0 | -31.6 | +0.00 |
| 6 | 14.607 | 438.2 | release_clank | capsizing wave crash | -10 | -16.0 | -29.6 | +0.00 |
| 7 | 14.607 | 438.2 | warning_clank | waiting ship: metal clank on dock | -7 | -13.0 | -26.6 | +0.00 |
| 8 | 24.598 | 737.9 | amb_farm2 (bed, integrated) | quiet river returns (deadpan-analogy-callback) | -30 | -30.0 | -43.6 | +0.00 |
| 9 | 32.270 | 968.1 | chickens_gone | hushed dock murmur | -13 | -19.0 | -32.9 | +0.00 |
| 10 | 32.270 | 968.1 | exploded_hit | aircraft swept, metal clank | -6 | -12.0 | -25.6 | +0.00 |
| 11 | 33.770 | 1013.1 | house_wreck | carrier deck wave | -5 | -11.0 | -24.6 | +0.00 |
| 12 | 38.098 | 1142.9 | doors_smash | seawater pumped into tanks | -5 | -11.0 | -24.6 | +0.00 |
| 13 | 38.098 | 1142.9 | empty_swell | bathtub water swell | -10 | -16.0 | -29.6 | +0.00 |
| 14 | 38.098 | 1142.9 | squeeze_creak | hull timbers creak | -9 | -15.0 | -28.6 | +0.00 |
| 15 | 40.379 | 1211.4 | cat_bell | bathtub bottle clink | -16 | -22.0 | -35.6 | +0.20 |
| 16 | 40.379 | 1211.4 | hands_strain | wind strain whoosh | -10 | -16.0 | -29.6 | +0.00 |
| 17 | 43.887 | 1316.6 | empty_pop | bottle settling soft pop | -5 | -11.0 | -24.6 | +0.00 |
| 18 | 49.634 | 1489.0 | survived_clank | memorial quiet clanks | -11 | -17.0 | -30.6 | +0.00 |
| 19 | 55.450 | 1663.5 | crater_steps | footsteps by memorial | -16 | -22.0 | -35.6 | +0.00 |
| 20 | 56.250 | 1687.5 | theatre_step | quiet footstep 2/3 by the crater | -16 | -22.0 | -35.6 | +0.20 |
| 21 | 57.050 | 1711.5 | theatre_step | quiet footstep 3/3 by the crater | -16 | -22.0 | -35.6 | +0.00 |
| 22 | 61.309 | 1839.3 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.6 | +0.30 |
