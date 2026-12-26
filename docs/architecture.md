# Architecture

1. Trend research: discover candidate topics from public trend signals and permitted APIs.
2. Competitor/context review: use public metadata and manually review content gaps; do not download/re-upload creator videos.
3. Opportunity scoring: demand 25, growth 20, competition gap 20, monetization 15,
   feasibility 10, language fit 10.
4. Audience-fit gate: keep one coherent audience on the current channel; route unrelated niches
   to a recommendation for a separate channel.
5. Script generation: original English/Hindi/Marathi/Hinglish scripts and localized adaptations.
6. Fact and rights review: cite claims internally, verify time-sensitive statements, use licensed/original assets.
7. Production: voiceover, visuals, subtitles, FFmpeg rendering, thumbnail and metadata.
8. Quality gate: originality, factual review, rights, audio, subtitle sync, encoding, metadata.
9. Publishing: YouTube OAuth consent and resumable upload; private/unlisted during initial tests.
10. Analytics: measure CTR, retention, views and subscribers, then feed learnings into research.

## Rollout
Phase 1: local API and opportunity scoring.
Phase 2: connect LLM and research sources.
Phase 3: voice, asset licensing, subtitle and FFmpeg rendering.
Phase 4: YouTube OAuth, private test uploads, then gated automatic publishing.
Phase 5: analytics and schedule automation.
