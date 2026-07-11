%global tl_name naive-ebnf
%global tl_revision 72843

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.0.18
Release:	%{tl_revision}.1
Summary:	EBNF in plain text
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/naive-ebnf
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/naive-ebnf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/naive-ebnf.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/naive-ebnf.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(filecontentsdef)
Requires:	texlive(l3kernel)
Requires:	texlive(pgfopts)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
With the help of this LaTeX package a context-free grammar (CFG) may be
rendered in a plain-text mode using a simplified Extended Backus-Naur
Form (EBNF) notation.

