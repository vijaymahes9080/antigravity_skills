# Example: Responsive Scroll-Driven 3D Landing Page (Mode B)

**Goal**: A responsive landing page where a fixed 3D hero scene transitions smoothly across 3 semantic HTML sections via scroll progress, while honoring `prefers-reduced-motion` and providing a 2D fallback if WebGL is unavailable.

## 1. Layout & Accessibility Structure
```tsx
// App.tsx
import { Suspense, useEffect, useState } from 'react';
import { HeroCanvas } from './scene/HeroCanvas';

export function App() {
  const [webglSupported, setWebglSupported] = useState(true);
  const [scrollProgress, setScrollProgress] = useState(0);

  useEffect(() => {
    try {
      const canvas = document.createElement('canvas');
      const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
      if (!gl) setWebglSupported(false);
    } catch {
      setWebglSupported(false);
    }
  }, []);

  useEffect(() => {
    const onScroll = () => {
      const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      setScrollProgress(Math.min(1, Math.max(0, window.scrollY / maxScroll)));
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  return (
    <div className="relative min-h-screen bg-slate-950 text-slate-100">
      {webglSupported ? (
        <div className="fixed inset-0 z-0 pointer-events-none" aria-hidden="true">
          <Suspense fallback={<div className="h-full w-full bg-slate-950" />}>
            <HeroCanvas scrollProgress={scrollProgress} />
          </Suspense>
        </div>
      ) : (
        <div className="fixed inset-0 z-0 bg-gradient-to-br from-slate-950 via-indigo-950 to-slate-900" aria-hidden="true" />
      )}

      <main className="relative z-10">
        <section className="min-h-screen flex items-center px-6 md:px-16">
          <div className="max-w-xl backdrop-blur-sm bg-slate-950/60 p-8 rounded-2xl border border-white/10">
            <h1 className="text-4xl md:text-6xl font-semibold tracking-tight">Spatial Precision</h1>
            <p className="mt-4 text-slate-300">Scroll to inspect the acoustic core and modular architecture.</p>
          </div>
        </section>
        {/* Additional semantic sections... */}
      </main>
    </div>
  );
}
```

## 2. Scroll-Driven Scene Rig (`src/scene/HeroCanvas.tsx`)
- Read `scrollProgress` via a mutable ref inside `useFrame` (or GSAP `ScrollTrigger` scrubbing a timeline) so scrolling never forces React component tree re-renders at 60 FPS.
- Under `prefers-reduced-motion: reduce`, keep the hero sculpture centered at a clean resting pose instead of sweeping camera paths.
- Keep `pointer-events-none` on the background canvas wrapper so text selection, links, and screen readers work normally on the foreground HTML.
