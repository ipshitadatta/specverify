module i2c_assertions(
    input logic clk,
    input logic rst_n,
    inout logic scl,
    inout logic sda
);

    // Property P1: never drive both scl and sda low simultaneously
    property p1_name;
        @(posedge clk) disable iff (!rst_n)
        not (scl == 0 && sda == 0);
    endproperty
    assert property(p1_name) else $error("P1 violated!");

    // Property P2: data is only transferred when scl is low
    property p2_name;
        @(posedge clk) disable iff (!rst_n)
        $stable(sda) |-> scl == 0;
    endproperty
    assert property(p2_name) else $error("P2 violated!");

endmodule