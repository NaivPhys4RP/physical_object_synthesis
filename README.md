# physical_object_synthesis

## Overview: PESG Philosophy
**Probabilistic Embodied Scene Grammars (PESG)** enable transparent, white-box **kino-dynamic object model synthesis** constrained by **sensors** (structural evidence), **actions** (kinematic and physical constraint evidence), and **language** (semantic and structural priors). By bridging causal physical modeling with multi-modal evidence, `physical_object_synthesis` generates CRAM-compatible object representations that power closed-loop, complex perception–action pipelines.

---

## Package Structure & CRAM Designator Integration
Each synthesized object is exported as a self-contained, CRAM-compatible **Python package** combining Pythonized parsing modules, structured OpenUSD scenes, and raw JSON/ontology semantics:

```text
physical_object_synthesis/
├── <object_name>/              # Self-contained object Python package (e.g., tube/)
│   ├── __init__.py             # Package entry point & load_model()
│   ├── model.py                # Full kino-dynamic object assembly
│   ├── definition.py           # Parts & links
│   ├── geometry.py             # Shapes & mesh references
│   ├── aesthetics.py           # Visual appearance & materials
│   ├── structural.py           # Structural properties
│   ├── joints.py               # Kinematic connections
│   ├── features.py             # Attachment sites & automated grasp poses
│   ├── states.py               # Canonical, fitted & removable states
│   ├── physics.py              # Mass, friction & collision properties
│   ├── documents.py            # Embedded JSON semantic records
│   ├── _assets.py              # Packed USD, meshes & textures
│   ├── _runtime/               # Shared types, kinematics & connection validation
│   └── <ObjectName>/           # Concrete scene & ontology files (scene.usda, object.owl, object.jsonld, object.json)
```

* **Automated Grasp Pose Extraction:** Automatically extracts feasible grasp poses and attachment features (`features.py`) directly from synthesized part geometry and semantic roles—providing native, ready-to-use grasp specifications for **CRAM Object Designators**.

---

## Generation Demo
*(Demo videos illustrating end-to-end model synthesis from RGB-D observations to CRAM-ready Python/USD packages will be attached here.)*

* **Interactive Model Synthesis & Metric Scaling:** `[Video Placeholder: RGB-D Perception -> Scaled USD & Python Package]`
* **Kinematic Fitting & State Estimation:** `[Video Placeholder: Joint Alignment & Removable Part States]`

---

## Applications in Complex Perception–Action Loops
* **Affordance & Functional Perception:** Reasoning over articulated parts, joint limits, and functional states (e.g., open vs. closed centrifuge configurations, removable caps, and container interiors). 
  ![Affordance and Functional Perception on Articulated Centrifuge](open_centrifuge3.png)
* **Automated Object Grasping:** Zero-shot and task-aware grasp selection via CRAM object designators populated with automatically extracted grasp poses and attachment sites.
* **Autonomous (Dis)Assembly:** Multi-step manipulation planning over removable parts, joint constraints, and state transitions (`reference` $\rightarrow$ `fitted` $\rightarrow$ `removed`).
