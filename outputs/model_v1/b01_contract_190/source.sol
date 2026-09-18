pragma solidity ^0.4.18;

contract Decompiled {


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
}

// dropped 4 malformed fragment(s) from the model output
