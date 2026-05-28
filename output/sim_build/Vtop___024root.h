// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtop.h for the primary calling header

#ifndef VERILATED_VTOP___024ROOT_H_
#define VERILATED_VTOP___024ROOT_H_  // guard

#include "verilated.h"


class Vtop__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtop___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    VL_IN8(clk,0,0);
    VL_IN8(rst_n,0,0);
    VL_IN8(start,0,0);
    VL_IN8(stop,0,0);
    VL_IN8(data_in,7,0);
    VL_OUT8(scl,0,0);
    VL_OUT8(sda,0,0);
    VL_OUT8(busy,0,0);
    VL_OUT8(done,0,0);
    CData/*0:0*/ i2c_controller__DOT__clk;
    CData/*0:0*/ i2c_controller__DOT__rst_n;
    CData/*0:0*/ i2c_controller__DOT__start;
    CData/*0:0*/ i2c_controller__DOT__stop;
    CData/*7:0*/ i2c_controller__DOT__data_in;
    CData/*0:0*/ i2c_controller__DOT__scl;
    CData/*0:0*/ i2c_controller__DOT__sda;
    CData/*0:0*/ i2c_controller__DOT__busy;
    CData/*0:0*/ i2c_controller__DOT__done;
    CData/*1:0*/ i2c_controller__DOT__state;
    CData/*2:0*/ i2c_controller__DOT__bit_cnt;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VicoFirstIteration;
    CData/*0:0*/ __Vtrigprevexpr___TOP__clk__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__rst_n__0;
    CData/*0:0*/ __VactContinue;
    IData/*31:0*/ __VactIterCount;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<1> __VicoTriggered;
    VlTriggerVec<2> __VactTriggered;
    VlTriggerVec<2> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtop__Syms* const vlSymsp;

    // PARAMETERS
    static constexpr CData/*1:0*/ i2c_controller__DOT__IDLE = 0U;
    static constexpr CData/*1:0*/ i2c_controller__DOT__STARTING = 1U;
    static constexpr CData/*1:0*/ i2c_controller__DOT__TRANSFER = 2U;
    static constexpr CData/*1:0*/ i2c_controller__DOT__STOPPING = 3U;

    // CONSTRUCTORS
    Vtop___024root(Vtop__Syms* symsp, const char* v__name);
    ~Vtop___024root();
    VL_UNCOPYABLE(Vtop___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
