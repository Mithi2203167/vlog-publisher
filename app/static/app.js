/* Small helpers shared by the extra pages. All text is inserted with textContent, never innerHTML. */
async function api(method, path, data) {
  const response = await fetch(path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: data ? JSON.stringify(data) : undefined,
  });
  const json = await response.json();
  if (!response.ok) throw new Error(json.error || "request failed");
  return json;
}

function setText(id, text) { document.getElementById(id).textContent = text; }

function currentAuthor() {
  try {
    const id = Number(localStorage.getItem("authorId")) || null;
    return id ? { id, name: localStorage.getItem("authorName") } : null;
  } catch (storageError) { return null; }
}

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function badge(status) { return element("span", "badge " + status, status); }

async function authorNames() {
  const names = {};
  for (const author of await api("GET", "/authors")) names[author.id] = author.name;
  return names;
}

function postContent(post) {
  if (post.kind === "article") return element("p", "content", post.body);
  const wrapper = element("p");
  if (/^https?:\/\//.test(post.video_url || "")) {
    const link = element("a", "video-link", "Watch the video");
    link.href = post.video_url;
    link.target = "_blank";
    link.rel = "noopener";
    wrapper.append(link);
  }
  return wrapper;
}
