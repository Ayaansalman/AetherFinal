/** A game as the feed / My Games / profile APIs return it. */
export interface GameCard {
  id: string;
  title: string;
  prompt: string;
  genre: string | null;
  status: string;
  qa_passed: boolean;
  is_published: boolean;
  published_at: string | null;
  created_at: string;
  thumbnail_url: string | null;
  play_url: string;
  plays: number;
  shares: number;
  likes: number;
  comments: number;
  liked_by_me: boolean;
  author: { id: string; username: string; display_name: string } | null;
}

export function timeAgo(iso: string | null) {
  if (!iso) return "";
  const seconds = Math.max(0, (Date.now() - new Date(iso).getTime()) / 1000);
  if (seconds < 60) return "just now";
  const steps: [number, string][] = [[60, "minute"], [3600, "hour"], [86400, "day"], [2592000, "month"], [31536000, "year"]];
  let unit = steps[0];
  for (const step of steps) if (seconds >= step[0]) unit = step;
  const n = Math.floor(seconds / unit[0]);
  return `${n} ${unit[1]}${n === 1 ? "" : "s"} ago`;
}
