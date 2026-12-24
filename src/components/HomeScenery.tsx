export function HomeScenery() {
  return (
    <svg
      className="home-scenery"
      viewBox="0 0 480 900"
      preserveAspectRatio="xMidYMid slice"
      aria-hidden="true"
    >
      <defs>
        <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3cb3fb" />
          <stop offset="0.52" stopColor="#8bd9ff" />
          <stop offset="1" stopColor="#e5f9ff" />
        </linearGradient>
        <radialGradient id="sunGlow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#fff6a8" stopOpacity="0.95" />
          <stop offset="0.55" stopColor="#ffe26b" stopOpacity="0.45" />
          <stop offset="1" stopColor="#ffe26b" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="hillFar" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#a9e283" />
          <stop offset="1" stopColor="#7acb67" />
        </linearGradient>
        <linearGradient id="hillMid" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#8cd86b" />
          <stop offset="1" stopColor="#59b959" />
        </linearGradient>
        <linearGradient id="meadow" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#b9ed7b" />
          <stop offset="1" stopColor="#89d562" />
        </linearGradient>
        <linearGradient id="roof" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ff8c4b" />
          <stop offset="1" stopColor="#dc4d2f" />
        </linearGradient>
      </defs>

      <rect width="480" height="900" fill="url(#skyGrad)" />
      <circle cx="402" cy="112" r="112" fill="url(#sunGlow)" />
      <circle cx="402" cy="112" r="48" fill="#ffe365" />
      <circle cx="388" cy="98" r="32" fill="#fff19b" opacity="0.72" />

      <g className="scenery-cloud cloud-a" fill="#ffffff">
        <ellipse cx="112" cy="206" rx="64" ry="25" opacity="0.86" />
        <ellipse cx="80" cy="190" rx="34" ry="24" opacity="0.92" />
        <ellipse cx="126" cy="182" rx="42" ry="31" opacity="0.92" />
        <ellipse cx="158" cy="199" rx="30" ry="19" opacity="0.82" />
      </g>
      <g className="scenery-cloud cloud-b" fill="#ffffff">
        <ellipse cx="370" cy="300" rx="72" ry="23" opacity="0.72" />
        <ellipse cx="340" cy="285" rx="35" ry="24" opacity="0.76" />
        <ellipse cx="389" cy="277" rx="43" ry="29" opacity="0.78" />
        <ellipse cx="422" cy="292" rx="27" ry="18" opacity="0.68" />
      </g>
      <g className="scenery-cloud cloud-c" fill="#ffffff" opacity="0.72">
        <ellipse cx="54" cy="340" rx="58" ry="17" />
        <ellipse cx="78" cy="327" rx="28" ry="20" />
        <ellipse cx="28" cy="329" rx="22" ry="15" />
      </g>

      <g fill="none" stroke="#3c7b9c" strokeWidth="2.4" strokeLinecap="round" opacity="0.55">
        <path d="M284 166q8-9 16 0q8-9 16 0" />
        <path d="M328 190q6-7 12 0q6-7 12 0" />
        <path d="M64 126q5-6 10 0q5-6 10 0" />
      </g>

      {/* Distant hills */}
      <path d="M0 516C66 448 148 452 210 494C274 438 370 436 480 488V900H0Z" fill="url(#hillFar)" />
      <path d="M0 566C78 506 150 514 230 548C318 498 398 506 480 552V900H0Z" fill="url(#hillMid)" />

      {/* Little farmhouse and trees on the ridge */}
      <g transform="translate(332 462)">
        <rect x="24" y="30" width="66" height="46" rx="6" fill="#fff1c9" stroke="#d59b59" strokeWidth="3" />
        <path d="M14 34L56 4L99 34Z" fill="url(#roof)" stroke="#b53c22" strokeWidth="3" strokeLinejoin="round" />
        <rect x="47" y="48" width="21" height="28" rx="5" fill="#c7783f" stroke="#995527" strokeWidth="2.4" />
        <rect x="31" y="42" width="15" height="15" rx="4" fill="#8cdcff" stroke="#fff6d8" strokeWidth="2.6" />
        <path d="M38.5 42v15M31 49.5h15" stroke="#fff6d8" strokeWidth="2" />
        <rect x="72" y="42" width="12" height="16" rx="3" fill="#8cdcff" stroke="#fff6d8" strokeWidth="2.4" />
        <path d="M81 16V-8" stroke="#8f5a30" strokeWidth="4" strokeLinecap="round" />
        <path d="M81 -6l16 6l-16 7Z" fill="#ffd646" stroke="#c58e1c" strokeWidth="2" strokeLinejoin="round" />
      </g>
      <g transform="translate(26 494)">
        <path d="M25 50V28" stroke="#8a5635" strokeWidth="7" strokeLinecap="round" />
        <circle cx="25" cy="16" r="24" fill="#57b754" />
        <circle cx="6" cy="24" r="17" fill="#70ca5e" />
        <circle cx="43" cy="24" r="18" fill="#65c15a" />
        <circle cx="21" cy="2" r="15" fill="#82d469" />
        <circle cx="12" cy="9" r="5" fill="#a6e680" opacity="0.8" />
      </g>
      <g transform="translate(438 522)">
        <path d="M14 36V16" stroke="#8a5635" strokeWidth="5" strokeLinecap="round" />
        <circle cx="14" cy="8" r="19" fill="#5fbe57" />
        <circle cx="3" cy="15" r="12" fill="#79d168" />
      </g>

      {/* Meadow and path */}
      <path d="M0 618C104 574 222 584 328 612C382 626 436 626 480 612V900H0Z" fill="url(#meadow)" />
      <path d="M236 612C214 656 204 694 226 734C252 778 320 822 372 900H222C186 826 138 786 126 734C116 690 154 646 190 612Z" fill="#f8e3ad" opacity="0.48" />
      <path d="M190 612C226 660 298 690 324 740C348 788 342 846 316 900" fill="none" stroke="#fff3cf" strokeWidth="24" strokeLinecap="round" opacity="0.45" />

      {/* Fence */}
      <g stroke="#fff8e6" strokeWidth="6" strokeLinecap="round" opacity="0.92">
        <path d="M0 574H112M0 598H132" />
        <path d="M22 558V612M54 556V614M86 562V616M114 574V620" />
      </g>
      <g stroke="#fff8e6" strokeWidth="6" strokeLinecap="round" opacity="0.86">
        <path d="M394 566H480M378 590H480" />
        <path d="M402 550V604M432 552V608M462 558V614" />
      </g>

      {/* Flowers */}
      {[
        { x: 48, y: 652, color: '#ff8baf', size: 5 },
        { x: 82, y: 678, color: '#fff7a1', size: 4 },
        { x: 36, y: 710, color: '#fff', size: 4 },
        { x: 426, y: 660, color: '#ffb3cf', size: 5 },
        { x: 456, y: 696, color: '#fff7a1', size: 4 },
        { x: 402, y: 706, color: '#a9e0ff', size: 4 },
        { x: 62, y: 744, color: '#ffd75a', size: 4 },
      ].map((flower, index) => (
        <g key={index} transform={`translate(${flower.x} ${flower.y})`}>
          <path d={`M0 0V${flower.size * 2.2}`} stroke="#4fa94f" strokeWidth="2.2" strokeLinecap="round" />
          {[0, 60, 120, 180, 240, 300].map((angle) => (
            <ellipse
              key={angle}
              cx="0"
              cy={-flower.size}
              rx={flower.size * 0.55}
              ry={flower.size * 0.85}
              fill={flower.color}
              transform={`rotate(${angle})`}
            />
          ))}
          <circle r={flower.size * 0.48} fill="#ffc23e" />
        </g>
      ))}
    </svg>
  );
}
