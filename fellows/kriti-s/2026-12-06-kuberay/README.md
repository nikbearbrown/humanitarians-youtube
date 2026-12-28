# Explainer — KubeRay: Running Ray Clusters on Kubernetes

- **Week:** 30 Nov – 6 Dec 2026
- **Type:** Topic explainer
- **Explainer video:** [Explainer Video](https://drive.google.com/file/d/1pD6MM92M3wcFLkco4vDt6GOTL8rwihPZ/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat teardown (about 1 minute 47 seconds, 16:9) of **KubeRay**, the open-source operator that runs Ray on Kubernetes.

The explainer walks through:
1. **Two schedulers:** Ray schedules tasks and actors; Kubernetes schedules pods and has no concept of a Ray cluster.
2. **The glue problem:** without KubeRay, every team hand-writes the same glue: deployments for the head and workers, a service, job scripts and its own recovery logic.
3. **Where KubeRay sits:** an operator between the two, so data scientists write Python for Ray while infrastructure engineers keep running Kubernetes with tools such as Prometheus and Grafana.
4. **Three custom resources:**

| Resource | Use |
|---|---|
| **RayCluster** | A long-running cluster |
| **RayJob** | A batch job: creates a cluster, submits the job once it is ready, and deletes the cluster when the job finishes, so nothing sits idle |
| **RayService** | Model serving around the clock: upgrades start a new cluster and switch traffic with zero downtime, and serving continues while the head pod restarts |

5. **The operator pattern:** you create a RayCluster resource; the operator watches it, reconciles, and creates the head pod and worker pods.
6. **Autoscaling:** with Ray's autoscaler, the cluster adds GPU worker pods only when tasks need them and deletes them when they don't, which saves money.

**Link to Carry the Couch:** the week 11 production design runs each simulation job with Ray on Kubernetes through KubeRay (on kind for local development), with worker pods that scale up for load and down when idle, and Prometheus and Grafana to watch the cluster during load tests.

Sources: *KubeRay: A Ray cluster management* (slides 4–15) and the Anyscale blog post "Running Ray at scale on Kubernetes with KubeRay" (15 Oct 2026).

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1pD6MM92M3wcFLkco4vDt6GOTL8rwihPZ/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/1cBuhpmX-IIyffm2fD-l1JUCxsy_nmGjz/view?usp=sharing).

## Attribution and Contribution

Work by Kriti S.: KubeRay slides and the Anyscale blog structured into a 12-beat teardown (`claude-liam-kuberay`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: choosing the sources (slides 4–15 and the Anyscale blog) on why Ray needs an operator on Kubernetes, the three custom resources, the operator pattern and autoscaling. AI assistance: Claude Code built the beat sheet and Remotion scenes, traced every claim to the slides or the blog, and ran the Gate T / Gate V checks.
