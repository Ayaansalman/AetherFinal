import fs from 'node:fs';
import path from 'node:path';
import ts from '../../aether-frontend/node_modules/typescript/lib/typescript.js';
const root=process.cwd();
const records=JSON.parse(fs.readFileSync('tmp/defense/source_inventory.json','utf8'));
for(const f of records){
 if(!/\.(tsx?|m?js)$/.test(f.path))continue;
 const source=ts.createSourceFile(f.path,fs.readFileSync(f.path,'utf8'),ts.ScriptTarget.Latest,true,f.path.endsWith('tsx')?ts.ScriptKind.TSX:ts.ScriptKind.TS);
 const symbols=[];
 function walk(n,scope=''){
  let name=n.name?.getText(source),kind=null;
  if(ts.isClassDeclaration(n))kind='class';
  else if(ts.isInterfaceDeclaration(n))kind='interface';
  else if(ts.isTypeAliasDeclaration(n))kind='type';
  else if(ts.isFunctionDeclaration(n))kind='function';
  else if(ts.isMethodDeclaration(n)||ts.isGetAccessorDeclaration(n))kind='method';
  else if(ts.isConstructorDeclaration(n)){kind='constructor';name='constructor';}
  else if(ts.isVariableDeclaration(n)&&n.initializer&&(ts.isArrowFunction(n.initializer)||ts.isFunctionExpression(n.initializer)))kind='function variable';
  if(kind&&name){const start=source.getLineAndCharacterOfPosition(n.getStart(source));const end=source.getLineAndCharacterOfPosition(n.getEnd());symbols.push({name:scope+name,line:start.line+1,end:end.line+1,kind});}
  const childScope=(ts.isClassDeclaration(n)&&name)?scope+name+'.':scope;
  ts.forEachChild(n,child=>walk(child,childScope));
 }
 walk(source);f.symbols=symbols;
}
fs.writeFileSync('tmp/defense/source_inventory.json',JSON.stringify(records,null,2));
console.log(`Indexed ${records.length} maintained code and style files`);
