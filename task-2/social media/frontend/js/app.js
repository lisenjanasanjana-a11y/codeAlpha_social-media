async function fetchFeed(cursor){
  const token = localStorage.getItem('access');
  const url = '/api/feed/?limit=10' + (cursor ? `&cursor=${encodeURIComponent(cursor)}` : '');
  const res = await fetch(url, { headers: { 'Authorization': token ? `Bearer ${token}` : '' } });
  if (!res.ok) throw new Error('Feed fetch failed');
  return res.json();
}

async function render(){
  const container = document.getElementById('feed');
  try{
    const data = await fetchFeed();
    data.results.forEach(p =>{
      const div = document.createElement('div');
      div.className = 'post';
      div.innerHTML = `<strong>${p.author.display_name || p.author.username}</strong><p>${p.content}</p><small>${p.created_at}</small>`;
      container.appendChild(div);
    });
  }catch(e){
    container.textContent = 'Unable to load feed.';
  }
}

render();
