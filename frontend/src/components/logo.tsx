export const Logo = ({ className }: { className?: string }) => (
  <span className={className}>
    <span className="flex items-center gap-2.5">
      <svg viewBox="0 0 32 32" className="size-6" aria-hidden><rect width="32" height="32" rx="8" fill="#eceef0" /><path d="M9 7.500h5v17H9z" fill="#0f1012" /><path d="M16.500 7.500 25 16l-8.500 8.500z" fill="#e08a24" /></svg>
      <span className="text-[15px] font-semibold tracking-tight">Reelforge</span>
    </span>
  </span>
);
