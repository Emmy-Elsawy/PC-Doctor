:- module(test_utils, [
    resolve_project_file/2,
    consult_project_file/1,
    valid_text/1
]).

resolve_project_file(RelFile, AbsPath) :-
    prolog_load_context(directory, CurrentDir),
    directory_file_path(ParentDir, _, CurrentDir),
    directory_file_path(ParentDir, RelFile, ParentPath),
    (   exists_file(ParentPath)
    ->  AbsPath = ParentPath
    ;   directory_file_path(CurrentDir, RelFile, CurrentPath),
        AbsPath = CurrentPath
    ).

consult_project_file(RelFile) :-
    resolve_project_file(RelFile, AbsPath),
    user:consult(AbsPath).

valid_text(Text) :-
    (   atom(Text)
    ;   string(Text)
    ),
    !.
