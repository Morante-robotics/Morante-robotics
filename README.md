![Morante · Robotics · Engineering](assets/banner.png)

# Hi, I'm Morante 👋

I work on **AI and data**, designing solutions and keeping an eye on what's next in physical AI.

I hold a **PhD in robotics** (UC3M) on how robots can learn actions
from human demonstrations, focusing on the *goal* of the action rather than copying the movement.
These days I'm back to building robots for fun.

<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/C++-00599C?logo=cplusplus&logoColor=white" alt="C++">
<img src="https://img.shields.io/badge/Arduino-00878F?logo=arduino&logoColor=white" alt="Arduino">
<img src="https://img.shields.io/badge/CAD_in_code-build123d-555" alt="CAD in code: build123d">
<img src="https://img.shields.io/badge/simulation-MuJoCo-555" alt="simulation: MuJoCo">
<img src="https://img.shields.io/badge/3D_printing-Bambu_Lab-555" alt="3D printing: Bambu Lab">
<img src="https://img.shields.io/badge/Claude_Code-D97757?logo=claude&logoColor=white" alt="Claude Code">
</p>

## The path

I'm learning how to apply AI assisted design on robotics by building robots as a series of capstones. Each one is independent, harder
than the one before, and built end to end: electronics, mechanics, code, photos and videos, in its own repository.
From the Spider-Bot on, each robot has a **build log** (the story step by step, dead ends included, so it can be
repeated) and an **AI log** (what was designed with AI help and how it was checked).

<img src="assets/roadmap.png" width="100%" alt="The capstone path: 0 Arduino Starter Kit (done), 1 Spider-Bot replica (done), 2 Air Reach Bracer (building now), 3 Quadruped (next), 4 Humanoid (next)">

| # | Capstone | Robot | What I learn | Status |
|---|---|---|---|---|
| 0 | [Arduino Starter Kit R4](https://github.com/Morante-robotics/arduino-starter-kit) | Projects from the Arduino Projects Book; Arduino Certification: Electronics and Physical Computing passed | Basic electronics, microcontroller programming: PWM, ADC, interrupts, sensors | Done |
| 1 | [Spider-Bot replica](https://github.com/Morante-robotics/spider-bot-replica) | Replica of the Avengers Campus Spider-Bot: 8 legs driven by one motor, LED eyes, walks when switched on | Soldering, CAD and 3D printing, linkages and gears, motor and battery sizing | Done |
| 2 | [Air Reach Bracer](https://github.com/Morante-robotics/air-reach-bracer) | A sensor bracelet for the forearm that reads what the hand does and, if it works, drives a robotic hand at a distance | Sensors on the body, real-time signals, machine learning on my own data, teleoperation | Building now |
| 3 | Quadruped | SpotMicro remixed for 12 bus servos, walking with a learned policy and following natural-language orders | ROS 2, simulation (MuJoCo), reinforcement learning, sim-to-real, VLM planning | Planned |
| 4 | Humanoid | Humanoid based on an open-source design, modified | Reinforcement learning in simulation, robot foundation models | Planned |

Videos of the builds: [youtube.com/@morante-robotics](https://www.youtube.com/@morante-robotics).

## Building now

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Morante-robotics/air-reach-bracer"><img src="assets/cards/air-reach-bracer.jpg" width="100%" alt="air-reach-bracer: concept picture of a hand with a sensor bracelet on the forearm, beside a robotic hand making the same gesture"></a>
<br><a href="https://github.com/Morante-robotics/air-reach-bracer"><b>air-reach-bracer</b></a> <img src="https://img.shields.io/badge/capstone%202%20·%20building%20now-fb8500" alt="capstone 2 · building now">
<br>A sensor bracelet for the forearm that reads what the hand does, to drive a robotic hand at a distance. First step: a study of which sensors could do it.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Morante-robotics/robotics-harness"><img src="assets/cards/robotics-harness.jpg" width="100%" alt="robotics-harness"></a>
<br><a href="https://github.com/Morante-robotics/robotics-harness"><b>robotics-harness</b></a> <img src="https://img.shields.io/badge/new-blue" alt="new">
<br>The method behind the builds, made reusable: Claude Code agents, skills and Python checks that take a 3D-printed robot from a brief to a verified, printable, documented build.
</td>
</tr>
</table>

## Done

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Morante-robotics/spider-bot-replica"><img src="assets/cards/spider-bot.jpg" width="100%" alt="spider-bot-replica: the finished robot, red, with its two eyes lit"></a>
<br><a href="https://github.com/Morante-robotics/spider-bot-replica"><b>spider-bot-replica</b></a> <img src="https://img.shields.io/badge/capstone%201%20·%20done-brightgreen" alt="capstone 1 · done">
<br>Fan-made Spider-Bot replica that walks: 8 legs driven by one motor, 3D-printed. Print files, assembly manual, build log, CAD in code, simulation.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Morante-robotics/arduino-starter-kit"><img src="assets/cards/arduino-starter-kit.jpg" width="100%" alt="arduino-starter-kit"></a>
<br><a href="https://github.com/Morante-robotics/arduino-starter-kit"><b>arduino-starter-kit</b></a> <img src="https://img.shields.io/badge/capstone%200%20·%20done-brightgreen" alt="capstone 0 · done">
<br>The Arduino Projects Book projects with my own code, circuits and videos.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Morante-robotics/desktop-hud"><img src="assets/cards/desktop-hud.jpg" width="100%" alt="desktop-hud"></a>
<br><a href="https://github.com/Morante-robotics/desktop-hud"><b>desktop-hud</b></a> <img src="https://img.shields.io/badge/workbench%20·%20done%20for%20now-brightgreen" alt="workbench · done for now">
<br>A sci-fi HUD as the macOS wallpaper: system, Claude Code, 3D printer, GitHub, weather. New panels may come with later capstones.
</td>
</tr>
</table>

## Archive

Earlier work in AI and data, kept as it was:

- [PoliticAI](https://github.com/Morante-robotics/PoliticAI): analysis of political and electoral data from Spain and the world (in Spanish)
- [dissimilarity-mapping-filtering](https://github.com/Morante-robotics/dissimilarity-mapping-filtering): unsupervised anomaly detection and demonstration selection (DMF), in Python and PySpark
- [machine-learning-knowledge-pills](https://github.com/Morante-robotics/machine-learning-knowledge-pills): short tutorials and talks on practical machine learning and data science
- [phd-thesis-cgda](https://github.com/Morante-robotics/phd-thesis-cgda): code, papers and slides of my PhD thesis on Continuous Goal-Directed Actions (UC3M, 2016)
- [distributed-machine-learning](https://github.com/Morante-robotics/distributed-machine-learning): machine learning algorithms on PySpark (2016)

## Find me

[YouTube](https://www.youtube.com/@morante-robotics) · [LinkedIn](https://www.linkedin.com/in/santimorante/) · [Google Scholar](http://scholar.google.es/citations?user=7_fJykAAAAAJ&hl=en)

## License

Each capstone's repository states its own license: code under the MIT License, texts, photos, videos and designs
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), except files derived from third-party designs,
which keep the license of the original.
