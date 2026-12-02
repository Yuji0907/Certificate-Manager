pragma Singleton
import QtQuick


QtObject {

        // ===================
        // COLORS 0 : LIGHT
        //        1 : DARK
        // ===================
        property int mode: 0
                property QtObject light: QtObject {
                        property color background: '#ffffff'
                                property color surfaceCalender: '#95a0ff'
                                        property color seccuss: '#478f3e'
                                                property color seccussLight: '#e5ffe5'
                                                        property color fail: '#f8615c'
                                                                property color failLight: '#ffc8be'
                                                        property color exeption: '#f8b45c'
                                                                property color exeptionLight: '#ffe3be'
                                                                        property color surfaceCalenderSelected: '#c077a6ff'
                                                                                property color surface: '#faf9f9ff'
                                                                                        property color transparent: '#00ffffff'
                                                                                                property color backdrop: '#a6000000'

                                                                                                        property color text: "#000000"
                                                                                                                property color primary: '#363c42'
                                                                                                                        property color borderDark: '#cac8c8'
                                                                                                                                property color borderColor: '#dddddd'
                                                                                                                                        property color borderLight: '#e0e0e0'
                                                                                                                                        }

                                                                                                                                        property QtObject dark: QtObject {
                                                                                                                                                property color background: "#1e1e1e"
                                                                                                                                                        property color text: "#f0f0f0"
                                                                                                                                                                property color primary: '#f0f0f0'
                                                                                                                                                                        property color borderColor: '#f0f0f0'
                                                                                                                                                                        }

                                                                                                                                                                        property QtObject current: mode === 0 ? light : dark
                                                                                                                                                                        }