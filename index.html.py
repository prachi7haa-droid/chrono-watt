<!DOCTYPE html>
<html>
<head>
    <title>Chrono-Watt 3D</title>
    <style>
        body {
            margin: 0;
            background: #020617;
            overflow: hidden;
            font-family: Arial;
        }

        .label {
            color: white;
            font-size: 14px;
            text-align: center;
        }
    </style>
</head>
<body>

<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>

<script>
const DATA = {{DATA}};

// ---------------- SCENE ----------------
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x020617);

const camera = new THREE.PerspectiveCamera(75, window.innerWidth/window.innerHeight, 0.1, 1000);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

// ---------------- LIGHT ----------------
const light = new THREE.PointLight(0xffffff, 2);
light.position.set(5, 5, 5);
scene.add(light);

// ---------------- FLOOR ----------------
const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(20, 20),
    new THREE.MeshStandardMaterial({ color: 0x111827 })
);
floor.rotation.x = -Math.PI / 2;
floor.position.y = -1;
scene.add(floor);

// ---------------- MACHINE CREATION ----------------
const machines = [];
const positions = [-3, 0, 3];

function getColor(energy, anomaly) {
    if (anomaly === -1) return 0xff0000; // red anomaly
    if (energy > 120) return 0xf97316;   // orange
    return 0x22c55e;                     // green
}

DATA.forEach((m, i) => {
    const cube = new THREE.Mesh(
        new THREE.BoxGeometry(),
        new THREE.MeshStandardMaterial({
            color: getColor(m.energy, m.anomaly),
            emissive: getColor(m.energy, m.anomaly),
            emissiveIntensity: 0.4
        })
    );

    cube.position.set(positions[i], 0, 0);
    cube.userData = m;

    scene.add(cube);
    machines.push(cube);

    // LABEL
    const div = document.createElement('div');
    div.className = 'label';
    div.innerHTML = "Machine " + m.machine;

    const label = new THREE.CSS2DObject(div);
    label.position.set(0, 1.5, 0);
    cube.add(label);
});

// ---------------- ENERGY FLOW LINE ----------------
const points = positions.map(x => new THREE.Vector3(x, 0, 0));

const line = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints(points),
    new THREE.LineBasicMaterial({ color: 0x22c55e })
);
scene.add(line);

// ---------------- PARTICLES (FLOW) ----------------
const particles = [];

for (let i = 0; i < 30; i++) {
    const p = new THREE.Mesh(
        new THREE.SphereGeometry(0.05),
        new THREE.MeshBasicMaterial({ color: 0x22c55e })
    );
    p.position.x = -3 + Math.random() * 6;
    scene.add(p);
    particles.push(p);
}

// ---------------- CAMERA ----------------
camera.position.z = 8;

// ---------------- ANIMATION ----------------
function animate() {
    requestAnimationFrame(animate);

    machines.forEach(cube => {
        cube.rotation.y += 0.01;

        // pulse if anomaly
        if (cube.userData.anomaly === -1) {
            const s = 1 + Math.sin(Date.now()*0.01)*0.3;
            cube.scale.set(s, s, s);
        }
    });

    // move particles (energy flow)
    particles.forEach(p => {
        p.position.x += 0.05;
        if (p.position.x > 3) p.position.x = -3;
    });

    renderer.render(scene, camera);
}

animate();

// ---------------- RESIZE ----------------
window.addEventListener('resize', () => {
    renderer.setSize(window.innerWidth, window.innerHeight);
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
});
</script>

</body>
</html>