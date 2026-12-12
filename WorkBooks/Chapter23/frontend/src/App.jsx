// import { useState } from 'react'
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'
// import './App.css'

// function App() {
//   const [count, setCount] = useState(0)

//   return (
//     <>
//       <section id="center">
//         <div className="hero">
//           <img src={heroImg} className="base" width="170" height="179" alt="" />
//           <img src={reactLogo} className="framework" alt="React logo" />
//           <img src={viteLogo} className="vite" alt="Vite logo" />
//         </div>
//         <div>
//           <h1>Get started</h1>
//           <p>
//             Edit <code>src/App.jsx</code> and save to test <code>HMR</code>
//           </p>
//         </div>
//         <button
//           type="button"
//           className="counter"
//           onClick={() => setCount((count) => count + 1)}
//         >
//           Count is {count}
//         </button>
//       </section>

//       <div className="ticks"></div>

//       <section id="next-steps">
//         <div id="docs">
//           <svg className="icon" role="presentation" aria-hidden="true">
//             <use href="/icons.svg#documentation-icon"></use>
//           </svg>
//           <h2>Documentation</h2>
//           <p>Your questions, answered</p>
//           <ul>
//             <li>
//               <a href="https://vite.dev/" target="_blank">
//                 <img className="logo" src={viteLogo} alt="" />
//                 Explore Vite
//               </a>
//             </li>
//             <li>
//               <a href="https://react.dev/" target="_blank">
//                 <img className="button-icon" src={reactLogo} alt="" />
//                 Learn more
//               </a>
//             </li>
//           </ul>
//         </div>
//         <div id="social">
//           <svg className="icon" role="presentation" aria-hidden="true">
//             <use href="/icons.svg#social-icon"></use>
//           </svg>
//           <h2>Connect with us</h2>
//           <p>Join the Vite community</p>
//           <ul>
//             <li>
//               <a href="https://github.com/vitejs/vite" target="_blank">
//                 <svg
//                   className="button-icon"
//                   role="presentation"
//                   aria-hidden="true"
//                 >
//                   <use href="/icons.svg#github-icon"></use>
//                 </svg>
//                 GitHub
//               </a>
//             </li>
//             <li>
//               <a href="https://chat.vite.dev/" target="_blank">
//                 <svg
//                   className="button-icon"
//                   role="presentation"
//                   aria-hidden="true"
//                 >
//                   <use href="/icons.svg#discord-icon"></use>
//                 </svg>
//                 Discord
//               </a>
//             </li>
//             <li>
//               <a href="https://x.com/vite_js" target="_blank">
//                 <svg
//                   className="button-icon"
//                   role="presentation"
//                   aria-hidden="true"
//                 >
//                   <use href="/icons.svg#x-icon"></use>
//                 </svg>
//                 X.com
//               </a>
//             </li>
//             <li>
//               <a href="https://bsky.app/profile/vite.dev" target="_blank">
//                 <svg
//                   className="button-icon"
//                   role="presentation"
//                   aria-hidden="true"
//                 >
//                   <use href="/icons.svg#bluesky-icon"></use>
//                 </svg>
//                 Bluesky
//               </a>
//             </li>
//           </ul>
//         </div>
//       </section>

//       <div className="ticks"></div>
//       <section id="spacer"></section>
//     </>
//   )
// }

// export default App

import { useEffect, useState } from 'react';
import { api } from './lib/api';
import { deletePost } from './lib/deletePost';
import { useRequest } from './hooks/useRequest';
import PostList, { readPosts } from './components/PostList';
import CreateForm from './components/CreateForm';
import EditForm from './components/EditForm';
import PostDetail from './components/PostDetail';
export default function App() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState('');
  const [editing, setEditing] = useState(null);
  const [detail, setDetail] = useState(null);
  const { busy, error, message, run } = useRequest();
  useEffect(() => {
    const controller = new AbortController();
    readPosts(controller.signal).then(setPosts)
      .catch(failure => { if (failure.name !== 'AbortError') setLoadError(failure.message); })
      .finally(() => { if (!controller.signal.aborted) setLoading(false); });
  return () => controller.abort();
}, []);
async function refresh() {
  setPosts(await api()); setLoadError('');
}
async function create(title) {
  return run(async () => {
    const saved = await api('', { method: 'POST', body: JSON.stringify({ title }) });
    setPosts(current => [...current, saved]);
    return saved;
  }, 'Record created.');
}
async function update(id, title) {
    return run(async () => {
      const saved = await api(`/${id}`, { method: 'PUT', body: JSON.stringify({ title }) });
      setPosts(current => current.map(post => post.id === id ? saved : post));
      if (detail?.id === id) setDetail(saved);
     setEditing(null); return saved;
    }, 'Record updated.');
  }
async function remove(post) {
  return run(async () => {
    if (!await deletePost(post)) return false;
    setPosts(current => current.filter(item => item.id !== post.id));
    if (editing?.id === post.id) setEditing(null);
    if (detail?.id === post.id) setDetail(null);
  return true;
  }, 'Record deleted.');
}
async function read(id) {
  await run(async () => { const post = await api(`/${id}`); setDetail(post); return post; });
}
return <main><h1>JomCode title CRUD</h1>
  <p>React + Chapter 15 FastAPI + PostgreSQL</p>
  <p role="alert">{error || loadError}</p><p role="status">{busy ? 'Working...' : message}</p>
  <button disabled={busy || loading} onClick={() => run(refresh)}>Refresh list</button>
  <CreateForm onCreate={create} busy={busy || loading} />
  {editing && <EditForm key={editing.id} post={editing} onUpdate={update}
  onCancel={() => setEditing(null)} busy={busy} />}
  <PostList posts={posts} loading={loading} busy={busy}
  onRead={read} onEdit={setEditing} onDelete={remove} />
  <PostDetail post={detail} onClose={() => setDetail(null)} />
</main>;
}