from django.contrib import messages
from django.shortcuts import render
from .services import organize_directory


def home(request):
    context = {"folder_path": "", "results": [], "counts": None, "log_file": ""}
    if request.method == "POST":
        folder_path = request.POST.get("folder_path", "").strip()
        action = request.POST.get("action", "preview")
        context["folder_path"] = folder_path

        if not folder_path:
            messages.error(request, "Please enter a folder path.")
            return render(request, "organizer/home.html", context)

        try:
            # Preview is always the safe default. Only the explicit organize button moves files.
            dry_run = action != "organize"
            results, counts, log_file = organize_directory(folder_path, dry_run=dry_run)
            context.update({"results": results, "counts": counts, "log_file": log_file})
            if dry_run:
                messages.success(request, "Preview completed. No files were moved.")
            else:
                messages.success(request, "File organization completed.")
        except (FileNotFoundError, NotADirectoryError, PermissionError, OSError) as error:
            messages.error(request, str(error))

    return render(request, "organizer/home.html", context)
