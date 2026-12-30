import assert from "node:assert/strict"
import {automation, route} from "./utk.mjs"
const examples = [
  ["Fix this crash","ascode-debug"], ["Debug this crash","ascode-debug"],
  ["Build a settings page","asdesign-ui"], ["Edit my email","aswrite-edit"],
  ["Find primary sources","asresearch-sources"], ["Is this worth doing?","ask-decide"]
]
for (const [prompt,id] of examples) {
  assert.equal(route(prompt),id)
  for (const experimentalFocus of [true,false]) {
    const auto=automation(100000,{experimentalFocus})
    const e={sessionID:"test",system:[{text:"<available_skills><skill><id>"+id+"</id><name>"+id+"</name><description>test</description></skill></available_skills>"}],tools:{skill:{description:""}},messages:[{role:"user",content:[{type:"text",text:prompt}]}]}
    auto.context(e)
    assert.ok(e.tools.skill.description.includes(id))
    e.messages[0].content[0].text="What is 2 + 2?"
    auto.context(e)
    assert.ok(!e.tools.skill.description.includes(id))
  }
}
for (const [catalog,expected] of [["systematic-debugging","systematic-debugging"],["ascode-build",""],["ascode-debug","ascode-debug"]]) {
  const e={sessionID:"test",system:[{text:"<id>"+catalog+"</id>"}],tools:{skill:{description:""}},messages:[{role:"user",content:[{type:"text",text:"Fix this crash"}]}]}
  const auto=automation()
  auto.context(e)
  auto.context(e)
  const hints=e.tools.skill.description.match(/Suggested workflow[^\n]+/g)||[]
  assert.equal(hints.length,expected ? 1 : 0)
  if(expected) assert.ok(hints[0].endsWith(expected+"."))
}
