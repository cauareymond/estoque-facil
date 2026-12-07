document.querySelectorAll('.delete').forEach(form=>form.addEventListener('submit',event=>{if(!confirm('Deseja excluir este produto?'))event.preventDefault();}));
