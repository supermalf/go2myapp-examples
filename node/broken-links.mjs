// Test every link and print the broken ones. Exit code 1 if there are any, so it can run on a schedule.
//   GO2MYAPP_KEY=… node broken-links.mjs
// go2myapp checks every link daily by itself; use this for a check of your own, such as after a release.
const api = "https://go2myapp.com/api/v1";
const ask = async (path, options = {}) => {
  const answer = await fetch(api + path, { ...options, headers: { Authorization: `Bearer ${process.env.GO2MYAPP_KEY}` } });
  if (!answer.ok) throw new Error(`${path}: ${answer.status} ${await answer.text()}`);
  return answer.json();
};

let broken = 0;
for (let page = 1; ; page++) {
  const { results, next } = await ask(`/links?per_page=100&page=${page}`);
  for (const link of results) {
    for (const { field, url, problem } of await ask(`/links/${link.id}/test`, { method: "POST" })) {
      if (!problem) continue;
      broken++;
      console.log(`${link.short_url}\t${field}\t${problem}\t${url}`);
    }
  }
  if (!next) break;
}
process.exitCode = broken ? 1 : 0;
