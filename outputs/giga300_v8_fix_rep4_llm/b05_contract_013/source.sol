pragma solidity ^0.6.1;

contract NotifyContract {
    address payable private _withdraw;

    function withdraw() external payable {
        _withdraw.transfer(address(this).balance);
    }
    function notify(address target, string memory data) public returns (bytes memory response) {
        (bool success, bytes memory returndata) = target.call(abi.encodePacked(bytes(data)));
        require(success);

        return returndata;
    }
}