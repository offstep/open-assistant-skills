import { Canvas } from "@react-three/fiber";
import { Float, Line, Stars } from "@react-three/drei";
import { Suspense, useEffect, useMemo, useState } from "react";
import * as THREE from "three";

function Core({ reducedMotion }: { reducedMotion: boolean }) {
  const core = (
    <>
      <mesh>
        <icosahedronGeometry args={[1.05, 2]} />
        <meshStandardMaterial color="#101b2a" metalness={0.82} roughness={0.22} wireframe />
      </mesh>
      <mesh scale={0.68}>
        <icosahedronGeometry args={[1, 2]} />
        <meshPhysicalMaterial color="#67e8f9" emissive="#0b5264" emissiveIntensity={0.7} metalness={0.55} roughness={0.18} transparent opacity={0.48} />
      </mesh>
      <mesh rotation={[Math.PI / 2.3, 0.2, 0.4]}>
        <torusGeometry args={[1.55, 0.008, 8, 160]} />
        <meshBasicMaterial color="#b69cff" />
      </mesh>
    </>
  );
  return reducedMotion ? <group>{core}</group> : <Float speed={0.7} rotationIntensity={0.16} floatIntensity={0.22}>{core}</Float>;
}

function Network() {
  const points = useMemo(() => Array.from({ length: 42 }, (_, i) => {
    const a = (i / 42) * Math.PI * 2;
    const r = 2.05 + Math.sin(i * 2.1) * 0.28;
    return new THREE.Vector3(Math.cos(a) * r, Math.sin(a * 2) * 0.65, Math.sin(a) * r);
  }), []);
  return <group>{points.map((point, i) => <mesh key={i} position={point.toArray()}><sphereGeometry args={[0.018, 8, 8]} /><meshBasicMaterial color={i % 3 === 0 ? "#b69cff" : "#67e8f9"} /></mesh>)}<Line points={points} color="#67e8f9" transparent opacity={0.18} lineWidth={0.5} /></group>;
}

export default function HeroScene() {
  const [reducedMotion, setReducedMotion] = useState(() => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  useEffect(() => {
    const query = window.matchMedia("(prefers-reduced-motion: reduce)");
    const update = () => setReducedMotion(query.matches);
    update();
    query.addEventListener("change", update);
    return () => query.removeEventListener("change", update);
  }, []);
  return (
    <div className="scene-wrap" aria-hidden="true">
      <div className="scene-fallback"><span /></div>
      <Canvas frameloop={reducedMotion ? "demand" : "always"} dpr={[1, 1.35]} camera={{ position: [0, 0, 6.8], fov: 42 }} gl={{ alpha: true, antialias: false, powerPreference: "low-power" }} fallback={<div className="scene-fallback"><span /></div>}>
        <Suspense fallback={null}>
          <ambientLight intensity={0.7} />
          <pointLight position={[4, 3, 4]} intensity={28} color="#67e8f9" />
          <pointLight position={[-3, -2, -2]} intensity={18} color="#9b7cff" />
          <Core reducedMotion={reducedMotion} />
          <Network />
          {!reducedMotion && <Stars radius={30} depth={8} count={500} factor={1.6} saturation={0} fade speed={0.12} />}
        </Suspense>
      </Canvas>
    </div>
  );
}