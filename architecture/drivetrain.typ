#import "@preview/fletcher:0.6.0": diagram, node, edge

#set page(paper: "us-legal", flipped: true)
#set text(14pt)
#set align(center + horizon)

#let ros-item(name, coord, type: "node", msg: none, pkg: none, notes: none) = {
  let shape = {
    if type == "node" { "ellipse" }
    if type == "topic" { "parallelogram" }
  }
  let section(body) = {
    box[
      #set align(left)
      #body
    ]
  }
  node(
    coord,
    {
      text(16pt, name)

      if msg != none [ \ #text(12pt)[msg fmt: #section(msg)] ]

      if pkg != none [ \ #text(12pt)[pkg: #section(pkg)] ]

      // if params.len() > 0 [ #params.join("\n") ]

      if notes != none [\ #text(10pt)[notes: #section(notes)]]
    },
    shape: shape,
  )
}

#diagram(
  node-stroke: 1pt,
  ros-item(`joy_node`, (0,0), pkg: `joy`),
  edge("-|>"),
  ros-item(`/joy`, (1,0), type: "topic", msg: `sensor_msgs/msg/Joy`),
  edge("-|>"),
  ros-item(`basic_drive`, (2,0), pkg: `basic_drive`),
  edge("-|>"),
  ros-item(
    `/set_drive`,
    (3,0),
    type: "topic",
    msg: [
      `basic_drive_msgs/msg/Drive`
      ```
      f32 left_drive
      f32 right_drive
      ```
    ],
  ),
  edge("-|>"),
  ros-item(`to_micro_serial`, (4,0)),
  edge("=>", [serial]),
  node((4,1), [Teensy], shape: "triangle"),
)
