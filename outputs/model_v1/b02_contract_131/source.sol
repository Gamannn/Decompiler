pragma solidity ^0.4.18;

contract Decompiled {


    function changeMedia(address _media) public {
        require(msg.sender == media);
        media = _media;
    }
    function changeDesigner(address _designer) public {
        require(msg.sender == designer);
        designer = _designer;
    }
    function changePartner1(address _partner1) public {
        require(msg.sender == partner1);
        partner1 = _partner1;
    }
    function changePartner3(address _partner3) public {
        require(msg.sender == partner3);
        partner3 = _partner3;
    }
    function changeDev(address _dev) public {
        require(msg.sender == dev);
        dev = _dev;
    }
    function changeReserve(address _reserve) public {
        require(msg.sender == dev);
        reserve = _reserve;
    }
    function changePartner2(address _partner2) public {
        require(msg.sender == partner2);
        partner2 = _partner2;
    }
    function () payable public {}
}

// dropped 2 malformed fragment(s) from the model output
