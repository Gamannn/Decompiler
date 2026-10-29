pragma solidity ^0.6.1;

library SafeERC20 {

    using Address for address;

    bytes4 private constant _TRANSFER_SELECTOR = bytes4(keccak256(bytes("transfer(address,uint256)")));
    bytes4 private constant _TRANSFERFROM_SELECTOR = bytes4(keccak256(bytes("transferFrom(address,address,uint256)")));

    function safeTransfer(IERC20 token, address to, uint256 value) internal {
        callOptionalReturn(token, abi.encodeWithSelector(_TRANSFER_SELECTOR, to, value));
    }

    function safeTransferFrom(IERC20 token, address from, address to, uint256 value) internal {
        callOptionalReturn(token, abi.encodeWithSelector(_TRANSFERFROM_SELECTOR, from, to, value));
    }

    function callOptionalReturn(IERC20 token, bytes memory data) private {

        assembly {

            let result := call(gas, token, 0, add(data, 0x20), mload(data), 0, 0)

            if eq(result, 0) { revert(0, returndatasize()) }
        }
    }
}

interface IERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Withdrawable {
    address private _withdraw;
    modifier onlyWithdraw() {
        require(msg.sender == _withdraw);
        _;
    }

    function withdraw() external payable onlyWithdraw {
        msg.sender.transfer(address(this).balance);
    }
    function notify(address token, string memory message) public pure returns (bytes memory) {
        return abi.encodePacked(message);
    }
}

