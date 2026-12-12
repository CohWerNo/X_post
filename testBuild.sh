rootFolder=$(cd -- "$(dirname -- "$0")" && pwd)

export PYTHONPATH="$rootFolder:$PYTHONPATH"

folder_lib="$rootFolder/lib"
folder_lib_htmlElements="$folder_lib/htmlElements"
folder_htmlElements_language="$folder_lib_htmlElements/language"

folder_global2="$folder_lib/global2"

folder_pyHTML="$rootFolder/pyHTML"
folder_css="$folder_pyHTML/css"

#python "$folder_css/cssStyle.py"
#python "$folder_htmlElements_language/language.py"
python "$folder_global2/error.py"

