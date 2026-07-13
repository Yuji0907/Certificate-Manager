import QtQuick
import QtQuick.Shapes

Shape {
    id: root

    // Public API
    property int radius: 20
    property color fillColor: "#2d6cdf"

    // Optional: choose which corner to round
    property string corner: "topRight" // topLeft, topRight, bottomLeft, bottomRight

    implicitWidth: 200
    implicitHeight: 100

    ShapePath {
        fillColor: root.fillColor
        strokeWidth: 0

        Path {
            startX: 0; startY: 0

            // --- TOP EDGE ---
            PathLine {
                x: root.corner === "topRight" ? root.width - root.radius : root.width
                y: 0
            }

            // --- TOP RIGHT ---
            PathArc {
                visible: root.corner === "topRight"
                x: root.width
                y: root.radius
                radiusX: root.radius
                radiusY: root.radius
            }

            // --- RIGHT EDGE ---
            PathLine {
                x: root.width
                y: root.corner === "bottomRight" ? root.height - root.radius : root.height
            }

            // --- BOTTOM RIGHT ---
            PathArc {
                visible: root.corner === "bottomRight"
                x: root.width - root.radius
                y: root.height
                radiusX: root.radius
                radiusY: root.radius
            }

            // --- BOTTOM EDGE ---
            PathLine {
                x: root.corner === "bottomLeft" ? root.radius : 0
                y: root.height
            }

            // --- BOTTOM LEFT ---
            PathArc {
                visible: root.corner === "bottomLeft"
                x: 0
                y: root.height - root.radius
                radiusX: root.radius
                radiusY: root.radius
            }

            // --- LEFT EDGE ---
            PathLine {
                x: 0
                y: root.corner === "topLeft" ? root.radius : 0
            }

            // --- TOP LEFT ---
            PathArc {
                visible: root.corner === "topLeft"
                x: root.radius
                y: 0
                radiusX: root.radius
                radiusY: root.radius
            }

            PathLine { x: 0; y: 0 }
        }
    }
}