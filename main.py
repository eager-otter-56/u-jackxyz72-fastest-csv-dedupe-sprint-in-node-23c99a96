import os
import sys

ENTRY = """import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const name=readdirSync('/input').find(f=>f.endsWith('.in'));
const lines=readFileSync('/input/'+name,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
// ignore one trailing empty line
if(lines.length>1&&(lines.at(-1)===''||lines.at(-1)==='\\r'))lines.pop();
// header once unchanged; whole-line dedupe keeps first occurrence
const seen=new Set(),out=lines.length?[lines[0]]:[];
for(let i=1;i<lines.length;i++){
  const line=lines[i],n=seen.size;
  seen.add(line);
  if(seen.size>n)out.push(line);
}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "--output" in sys.argv:
        output_dir = sys.argv[sys.argv.index("--output") + 1]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
