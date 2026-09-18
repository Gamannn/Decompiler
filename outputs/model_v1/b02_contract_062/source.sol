pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function revokeOracle(address _oracle) external {
        require(msg.sender == owner);
        oracle[_oracle] = false;
    }
    function getSwapStatus(address _buyer, address _seller, address _assetContract, bytes _assetId, bytes32 _amount) public view returns (uint32) {
        require(_amount > 0);
        require(_amount <= _assetId.length);
        require(_amount <= _assetId.length.sub(32));
        return swapStatus(_buyer, _seller, _assetContract, _assetId, _amount);
    }
    function approveOracle(address _oracle) external {
        require(msg.sender == owner);
        oracle[_oracle] = true;
    }
}

// dropped 7 malformed fragment(s) from the model output
