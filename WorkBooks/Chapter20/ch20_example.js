// Worked example 1: Values, conditions and loops
console.log("Worked example 1: Values, conditions and loops");
const title = ' Hello '.trim();
let views = 0;
for (const value of [3, 7]) views += value;
const label = views >= 10 ? 'Popular' : 'New';
console.log(title, views, label);
console.log(null === undefined);

// Worked example 2: Functions and defaults
console.log("Worked example 2: Functions and defaults");
export function preview(text, limit = 5) {
    return text.trim().slice(0, limit);
}
const shout = text => text.toUpperCase();
console.log(shout(preview(' Hello world ')));

// Worked example 3: Arrays, objects and destructuring
console.log("Worked example 3: Arrays, objects and destructuring");
const posts = [{ id: 'p1', title: 'Hello', views: 3 },
               { id: 'p2', title: 'Launch', views: 12 },
               { id: 'p3', title: 'Break', views: 15}];
const titles = posts.filter(post => post.views >= 10)
    .map(({ title}) => title);
console.log(titles.join(', '));

// Worked example 4: Immutable updates and JSON
console.log("Worked example 4: Immutable updates and JSON");
const original = { id: 'p1', title: 'Hello' };
const updated = { id: 'p2', title: 'Revised' };
console.log(original.title, updated.title);
const restored = JSON.parse(JSON.stringify(updated));
console.log(restored.id === 'p1');