export default function PostDetail({ post, onClose }) {
  if (!post) return null;

  return (
    <section aria-labelledby="detail-heading">
      <h2 id="detail-heading">Record details</h2>
      <p><strong>ID:</strong> {post.id}</p>
      <p><strong>Title:</strong> {post.title}</p>
      <button onClick={onClose}>Close</button>
    </section>
  );
}