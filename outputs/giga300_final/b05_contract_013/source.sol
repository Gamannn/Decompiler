pragma solidity ^0.6.0;

contract Withdrawable {
    address payable private _withdraw;
    event Withdrawal(address indexed to, uint amount);
    modifier onlyWithdraw {
        require(msg.sender == _withdraw, "Only the withdrawal address can call this.");
        _;
    }

    function withdraw() external {
        _withdraw.transfer(address(this).balance);
    }
}


// dropped 2 malformed fragment(s) from the model output
