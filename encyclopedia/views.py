from django.shortcuts import render, redirect

from . import util

import markdown2, markdown


def index(request):
    entries = util.list_entries()
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request,title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {"message": "Entry not found"})
    
    return render(request,"encyclopedia/entry.html",{"title":title,
                                                     "content": markdown2.markdown(content)} )    

def title(request):
    return render(request, "encyclopedia/title.html", util )

def search(request):
    query = request.GET.get('q', '')
    if not query:
        return redirect('index')
    
    # Get all entries
    all_entries = util.list_entries()
    
    # Check for exact match (case-insensitive)
    for entry in all_entries:
        if entry.lower() == query.lower():
            # Redirect to the entry page
            return redirect('entry', title=entry)
    
    # If no exact match, find substring matches
    matching_entries = []
    for entry in all_entries:
        if query.lower() in entry.lower():
            matching_entries.append(entry)

    # Render search results page
    return render(request, "encyclopedia/search_results.html", {
        "query": query,
        "entries": matching_entries
    })