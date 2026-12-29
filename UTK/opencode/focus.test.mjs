import assert from "node:assert/strict"
import {automation} from "./utk.mjs"
const auto=automation()
const ctx={messages:[{role:"user",content:[{type:"text",text:"Edit types.py"}]}]}
{
  const skill={description:"Load a skill"}
  const event={sessionID:"edit",messages:[...ctx.messages,{role:"assistant",content:[{type:"text",text:"x".repeat(5000)}]}],
    tools:{read:{description:"Read"},edit:{},skill},system:[]}
  auto.context(event)
  assert.doesNotMatch(event.tools.read.description,/Search first|Locate symbols with grep/)
  assert.match(event.tools.skill.description,/Load required skills together/)
  assert.equal(skill.description,"Load a skill")
  assert.equal(event.tools.read.description.includes("Tracked paths"),false)
}
for(const [goal,expected] of [["Convert values into a list",true],["Return an array",false],["Read a list",false],["Return a list UTK_RAW",false]]){
  const event={sessionID:"output",messages:[{role:"user",content:[{type:"text",text:goal+" in app.py"}]}],tools:{read:{description:"Read"},patch:{description:"Patch"}},system:[{text:"Base"}]}
  auto.context(event)
  assert.equal(event.tools.patch.description.includes("list comprehension"),expected)
  auto.after({sessionID:"output",tool:"patch",status:"completed",input:{patchText:"+    return (x for x in xs)"}})
  auto.context(event)
  assert.equal(event.system[0].text.includes("produces a generator"),expected)
}
