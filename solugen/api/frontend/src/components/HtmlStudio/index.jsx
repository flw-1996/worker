import { Player } from '@remotion/player';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring } from 'remotion';

// ── Text Slide ────────────────────────────────────────────────────────────────
const TextSlide = ({ slides, durationPerSlide }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const framesPerSlide = Math.floor(fps * durationPerSlide);
  const slideIndex = Math.min(Math.floor(frame / framesPerSlide), slides.length - 1);
  const localFrame = frame % framesPerSlide;
  const slide = slides[slideIndex];
  const opacity = interpolate(localFrame, [0, 15], [0, 1], { extrapolateRight: 'clamp' });
  const y = interpolate(localFrame, [0, 15], [30, 0], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ backgroundColor: slide.bg, justifyContent: 'center', alignItems: 'center', flexDirection: 'column' }}>
      <div style={{ opacity, transform: `translateY(${y}px)`, textAlign: 'center', padding: '40px' }}>
        <h1 style={{ color: slide.color, fontSize: '64px', fontWeight: 'bold', margin: '0 0 20px', fontFamily: 'sans-serif' }}>{slide.title}</h1>
        <p style={{ color: slide.color, fontSize: '32px', opacity: 0.8, margin: 0, fontFamily: 'sans-serif' }}>{slide.subtitle}</p>
      </div>
    </AbsoluteFill>
  );
};

// ── Bar Chart ─────────────────────────────────────────────────────────────────
const BarChart = ({ data, title }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [0, 45], [0, 1], { extrapolateRight: 'clamp' });
  const maxVal = Math.max(...data.map(d => d.value));
  return (
    <AbsoluteFill style={{ backgroundColor: '#1a1a2e', padding: '60px', flexDirection: 'column', fontFamily: 'sans-serif' }}>
      <h2 style={{ color: '#eee', textAlign: 'center', fontSize: '40px', marginBottom: '40px', marginTop: 0 }}>{title}</h2>
      <div style={{ display: 'flex', alignItems: 'flex-end', gap: '20px', height: '400px', justifyContent: 'center' }}>
        {data.map((d, i) => {
          const h = (d.value / maxVal) * 400 * progress;
          return (
            <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '8px' }}>
              <span style={{ color: '#fff', fontSize: '20px' }}>{d.value}</span>
              <div style={{ width: '80px', height: h, backgroundColor: d.color || '#4ecdc4', borderRadius: '4px 4px 0 0' }} />
              <span style={{ color: '#aaa', fontSize: '18px' }}>{d.label}</span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ── KPI Dashboard ─────────────────────────────────────────────────────────────
const KpiCard = ({ kpi, delay }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const progress = spring({ frame: frame - delay, fps, config: { damping: 12 } });
  const value = Math.round(interpolate(progress, [0, 1], [0, kpi.value]));
  return (
    <div style={{
      backgroundColor: kpi.bg || '#16213e', borderRadius: '16px', padding: '30px',
      transform: `scale(${interpolate(progress, [0, 1], [0.8, 1])})`,
      opacity: progress, textAlign: 'center', flex: 1, fontFamily: 'sans-serif'
    }}>
      <div style={{ color: kpi.color || '#4ecdc4', fontSize: '56px', fontWeight: 'bold' }}>{value}{kpi.unit || ''}</div>
      <div style={{ color: '#aaa', fontSize: '20px', marginTop: '8px' }}>{kpi.label}</div>
    </div>
  );
};

const KpiDashboard = ({ kpis, title }) => (
  <AbsoluteFill style={{ backgroundColor: '#0f0f23', padding: '60px', flexDirection: 'column', gap: '30px', fontFamily: 'sans-serif' }}>
    <h1 style={{ color: '#fff', textAlign: 'center', fontSize: '44px', margin: '0 0 20px' }}>{title}</h1>
    <div style={{ display: 'flex', gap: '24px', flex: 1 }}>
      {kpis.map((kpi, i) => <KpiCard key={i} kpi={kpi} delay={i * 8} />)}
    </div>
  </AbsoluteFill>
);

// ── Component resolver ────────────────────────────────────────────────────────
const makeComponent = (config) => {
  const { type, slides, data, kpis, title, durationPerSlide = 3 } = config;
  if (type === 'text_slide') return () => <TextSlide slides={slides} durationPerSlide={durationPerSlide} />;
  if (type === 'bar_chart')  return () => <BarChart data={data} title={title} />;
  if (type === 'kpi_dashboard') return () => <KpiDashboard kpis={kpis} title={title} />;
  return () => <AbsoluteFill style={{ backgroundColor: '#000', justifyContent: 'center', alignItems: 'center' }}><span style={{ color: '#fff' }}>Unknown type</span></AbsoluteFill>;
};

// ── Main export ───────────────────────────────────────────────────────────────
export default function HtmlStudio({ config }) {
  const { fps = 30, duration = 10, type } = config;
  const totalFrames = fps * duration;
  const Component = makeComponent(config);

  return (
    <div style={{ margin: '16px 0', borderRadius: '12px', overflow: 'hidden', boxShadow: '0 4px 24px rgba(0,0,0,0.3)' }}>
      <Player
        component={Component}
        durationInFrames={totalFrames}
        fps={fps}
        compositionWidth={1280}
        compositionHeight={720}
        style={{ width: '100%', aspectRatio: '16/9' }}
        controls
        loop
      />
    </div>
  );
}
